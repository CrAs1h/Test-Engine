# _*_ coding: utf-8 _*_
# Time:     2024/1/16 15:39
# Author:   Otter.Lin
# Describe:
from decimal import Decimal
import allure
import pytest

from test_case.aliex_spot.account_utils import *
from utils.database.impala import Impala
from utils.context_function.time import TimeUtils
from utils.context_function.calculate import round_


@allure.epic("现货")
@allure.feature("资产备份")
@allure.severity("normal")
class TestAssetsStatisticWalletSevenAndThirty:
    hot_user = Impala('ods').query("select user_id from ods_superex_big_data_user_hotspot")
    today = TimeUtils().calculate_time(time_format='D', time_type='datetime')
    yesterday = TimeUtils().calculate_time(today, time_format='D', days=-1)
    seven_day = TimeUtils().calculate_time(today, time_format='D', days=-8)
    seven_day_charge = TimeUtils().calculate_time(today, time_format='D', days=-7)
    thirty_day = TimeUtils().calculate_time(today, time_format='D', days=-31)
    thirty_day_charge = TimeUtils().calculate_time(today, time_format='D', days=-30)

    impala_dws = Impala('dws')
    impala_ads = Impala('ads')

    def setup_class(self):
        """
        删除数据
        :return:
        """
        TestAssetsStatisticWalletSevenAndThirty.hot_user = [x['user_id'] for x in self.hot_user]

    @allure.story('钱包7日')
    def test_wallet_seven(self):

        for user_id in self.hot_user:
            if user_id != 20221021:
                # pass
                continue

            # 查询昨日(期末)数据
            end_sql = f"select * from ads_user_assets_statistics_wallet_day where user_id={user_id} and dt='{self.yesterday}'"
            end_info = self.impala_ads.query(end_sql)

            # 查询期初数据
            start_sql = f"select * from ads_user_assets_statistics_wallet_day where user_id={user_id} and dt='{self.seven_day}'"
            start_info = self.impala_ads.query(start_sql)

            # 查询 7 日数据是否生成
            _sql = f"select * from ads_user_assets_statistics_wallet_seven where user_id={user_id} and dt='{self.yesterday}' order by create_time desc"
            result_assert = self.impala_ads.query(_sql)

            # 没有期末或者期初数据则跳过
            if len(end_info) != 1 or len(start_info) != 1:
                # 不用计算，跳过，判断数据库没有计算
                assert len(result_assert) == 0
                continue

            # 获取值
            end = Decimal(end_info[0]['total_usdt'])
            position = Decimal(end_info[0]['position_usdt'])
            start = Decimal(start_info[0]['total_usdt'])

            # 查询充值数据
            sql = (
                f"select ifnull(sum(net_usdt),0) as net_usdt,ifnull(sum(in_usdt),0) as in_usdt from dws_user_transfer"
                f" where user_id={user_id} and type=3 and dt between '{self.seven_day_charge}' and '{self.yesterday}'")
            charge_info = self.impala_dws.query(sql)
            try:
                charge = charge_info[0]['net_usdt']
                charge_in = charge_info[0]['in_usdt']
            except IndexError:
                charge = Decimal('0')
                charge_in = Decimal('0')

            # 通过公式计算 盈亏、盈亏率
            income = end - start - charge + position
            rate = round_(income / (start + charge_in) * 100, 10, 2)
            INFO.logger.error(f"PY: 盈亏：{income} >>> 盈亏率：{rate}")

            profit_and_loss = result_assert[0]['profit_and_loss']
            profit_and_loss_ratio = round_(result_assert[0]['profit_and_loss_ratio'], 10, 2)
            INFO.logger.error(f"DB: 盈亏：{profit_and_loss} >>> 盈亏率：{profit_and_loss_ratio}")

            # 断言
            assert round_(profit_and_loss, 12, 2) == round_(income, 12, 2)
            assert profit_and_loss_ratio == rate

    @allure.story('钱包30日')
    def test_wallet_thirty(self):

        for user_id in self.hot_user:
            if user_id != 20221021:
                # pass
                continue

            # 查询昨日(期末)数据
            end_sql = f"select * from ads_user_assets_statistics_wallet_day where user_id={user_id} and dt='{self.yesterday}'"
            end_info = self.impala_ads.query(end_sql)

            # 查询期初数据
            start_sql = f"select * from ads_user_assets_statistics_wallet_day where user_id={user_id} and dt='{self.thirty_day}'"
            start_info = self.impala_ads.query(start_sql)

            # 查询 7 日数据是否生成
            _sql = f"select * from ads_user_assets_statistics_wallet_thirty where user_id={user_id} and dt='{self.yesterday}' order by create_time desc"
            result_assert = self.impala_ads.query(_sql)

            # 没有期末或者期初数据则跳过
            if len(end_info) != 1 or len(start_info) != 1:
                # 不用计算，跳过，判断数据库没有计算
                assert len(result_assert) == 0
                continue

            # 获取值
            end = Decimal(end_info[0]['total_usdt'])
            position = Decimal(end_info[0]['position_usdt'])
            start = Decimal(start_info[0]['total_usdt'])

            # 查询充值数据
            sql = (
                f"select ifnull(sum(net_usdt),0) as net_usdt,ifnull(sum(in_usdt),0) as in_usdt from dws_user_transfer"
                f" where user_id={user_id} and type=3 and dt between '{self.thirty_day_charge}' and '{self.yesterday}'")
            charge_info = self.impala_dws.query(sql)
            try:
                charge = charge_info[0]['net_usdt']
                charge_in = charge_info[0]['in_usdt']
            except IndexError:
                charge = Decimal('0')
                charge_in = Decimal('0')

            # 通过公式计算 盈亏、盈亏率
            income = end - start - charge + position
            rate = round_(income / (start + charge_in) * 100, 10, 2)
            INFO.logger.error(f"PY: 盈亏：{income} >>> 盈亏率：{rate}")

            profit_and_loss = result_assert[0]['profit_and_loss']
            profit_and_loss_ratio = round_(result_assert[0]['profit_and_loss_ratio'], 10, 2)
            INFO.logger.error(f"DB: 盈亏：{profit_and_loss} >>> 盈亏率：{profit_and_loss_ratio}")

            # 断言
            assert round_(profit_and_loss, 12, 2) == round_(income, 12, 2)
            assert profit_and_loss_ratio == rate

    def setup(self):
        INFO.logger.info('')
        INFO.logger.info('*' * 20 + 'start' + '*' * 20)

    def teardown(self):
        INFO.logger.info('*' * 20 + 'end' + '*' * 20)

    @pytest.mark.skip
    def test_init_data(self):
        """
        truncate table ads_user_assets_statistics_wallet_day;
        truncate table ads_user_assets_statistics_wallet_seven;
        truncate table ads_user_assets_statistics_wallet_thirty;
        select * from  ads_user_assets_statistics_wallet_day order by create_time desc;
        :return:
        """
        # todo
        user_id = 20221021
        for x in range(-35, 1):
            now = TimeUtils().calculate_time(time_format='D', time_type='datetime', days=x)

            _id = str(now) + ".000_" + str(user_id)
            usdt = str(round(uniform(0, 20000), 6))
            p = str(round(uniform(-200, 200), 6))

            ads_now = TimeUtils().calculate_time(time_format='D', time_type='str', days=x) + ' 00:00:00'
            ads_time = TimeUtils().calculate_time(now, time_format='D', time_type='str', days=-1)

            sql = f"INSERT INTO ads_user_assets_statistics_wallet_day PARTITION(dt='{ads_time}') VALUES('{_id}',{user_id},{usdt},{p},'{ads_now}')"
            print(sql)
            self.impala_ads.execute(sql)


if __name__ == '__main__':
    pass
