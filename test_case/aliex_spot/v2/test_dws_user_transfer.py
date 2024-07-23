# _*_ coding: utf-8 _*_
# Time:     2024/1/16 11:51
# Author:   Otter.Lin
# Describe:
import allure
import pytest

from test_case.aliex_spot.account_utils import *
from utils.context_function.calculate import round_
from utils.context_function.time import TimeUtils
from utils.database.impala import Impala


@allure.epic("现货")
@allure.feature("资产备份")
@allure.severity("normal")
class TestSpotNetTransferInDay:
    hot_user = Impala('ods').query("select user_id from ods_superex_big_data_user_hotspot")
    today = TimeUtils().get_now_time('D')
    yesterday = TimeUtils().calculate_time(time_format='D', days=-1)
    impala = Impala('dws')

    def setup_class(self):
        INFO.logger.info(f"今日：{self.today}     昨日：{self.yesterday}")
        TestSpotNetTransferInDay.hot_user = [x['user_id'] for x in self.hot_user]

    @allure.story('现货净划转')
    def test_spot_today_transfer(self):
        for user_id in self.hot_user:
            # 我的计算结果
            in_amount = get_transfer_in_amount(user_id, transfer_type='spot', is_yesterday=True)
            out_amount = get_transfer_out_amount(user_id, transfer_type='spot', is_yesterday=True)
            self.assert_data(user_id, in_amount, out_amount, 1)

    @allure.story('合约净划转')
    def test_swap_today_transfer(self):
        for user_id in self.hot_user:
            # 我的计算结果
            in_amount = get_transfer_in_amount(user_id, transfer_type='swap', is_yesterday=True)
            out_amount = get_transfer_out_amount(user_id, transfer_type='swap', is_yesterday=True)
            self.assert_data(user_id, in_amount, out_amount, 2)

    @allure.story('充值提现订单')
    def test_charge_withdraw(self):
        for user_id in self.hot_user:
            # 我的计算结果
            in_amount = get_charge_amount(user_id, is_yesterday=True)
            out_amount = get_withdraw_amount(user_id, is_yesterday=True)
            self.assert_data(user_id, in_amount, out_amount, 3)

    def assert_data(self, user_id, in_amount, out_amount, _type):
        """
        :param user_id:
        :param in_amount:
        :param out_amount:
        :param _type: 1:现货净划入2:合约净划入3:充值类 4.自由区净划入 5.自由区充值'
        :return:
        """
        if user_id == 20221021:
            INFO.logger.error('!' * 10)

        INFO.logger.warning(f'当前用户：{user_id}')
        # 数据库结果
        data = self.impala.query(
            f"select * from dws_user_transfer where user_id ={user_id} and dt='{self.yesterday}' and type={_type}"
        )
        in_out = in_amount - out_amount
        # 跳过
        if in_out == 0 and in_amount == 0 and out_amount == 0:
            assert len(data) == 0
            return

        # 断言数据
        if len(data) != 1:
            raise AssertionError(f'{user_id} - {self.yesterday}数据库查询到结果条数为【{len(data)}】')

        INFO.logger.info(f"PY入金：{in_amount}")
        INFO.logger.info(f"DB入金：{data[0]['in_usdt']}")
        INFO.logger.info(f"PY出金：{out_amount}")
        INFO.logger.info(f"DB出金：{data[0]['out_usdt']}")
        INFO.logger.info(f"PY净入：{in_out}")
        INFO.logger.info(f"DB净入：{data[0]['net_usdt']}")

        # 保留6位 截取
        assert round_(in_out, 4, 2) == round_(data[0]['net_usdt'], 4, 2)
        assert round_(in_amount, 4, 2) == round_(data[0]['in_usdt'], 4, 2)
        assert round_(out_amount, 4, 2) == round_(data[0]['out_usdt'], 4, 2)

    def setup(self):
        INFO.logger.info('')
        INFO.logger.info('*' * 20 + 'start' + '*' * 20)

    def teardown(self):
        INFO.logger.info('*' * 20 + 'end' + '*' * 20)

    @pytest.mark.skip
    def test_init_data(self):
        """
        truncate table dws_user_transfer;
        select * from  dws_user_transfer order by dt desc;
        :return:
        """
        # todo
        user_id = 20221021
        impala_ads = Impala('dws')
        for x in range(-32, 2):
            now = TimeUtils().calculate_time(time_format='D', time_type='datetime', days=x)

            _id = str(now) + ".000_" + str(user_id)
            a = str(round(uniform(0, 20000), 6))
            b = str(round(uniform(0, 20000), 6))
            c = Decimal(a) - Decimal(b)

            ads_time = TimeUtils().calculate_time(now, time_format='D', time_type='str', days=-1)

            sql = f"INSERT INTO dws_user_transfer PARTITION(dt='{ads_time}') VALUES({user_id},{a},{b},{c},1)"
            print(sql)
            impala_ads.execute(sql)

            a = str(round(uniform(0, 20000), 6))
            b = str(round(uniform(0, 20000), 6))
            c = Decimal(a) - Decimal(b)
            sql = f"INSERT INTO dws_user_transfer PARTITION(dt='{ads_time}') VALUES({user_id},{a},{b},{c},2)"
            print(sql)
            impala_ads.execute(sql)

            a = str(round(uniform(0, 20000), 6))
            b = str(round(uniform(0, 20000), 6))
            c = Decimal(a) - Decimal(b)
            sql = f"INSERT INTO dws_user_transfer PARTITION(dt='{ads_time}') VALUES({user_id},{a},{b},{c},3)"
            print(sql)
            impala_ads.execute(sql)


if __name__ == '__main__':
    pass
