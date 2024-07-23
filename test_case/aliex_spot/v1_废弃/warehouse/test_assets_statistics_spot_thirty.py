# _*_ coding: utf-8 _*_
# Time:     2023/11/30 17:02
# Author:   Otter.Lin
# Describe:
from time import sleep

import allure

from test_case.aliex_spot.account_utils import *
from utils.context_function.calculate import round_
from utils.context_function.time import TimeUtils
from utils.database.redshift import RedShift


@allure.epic("现货")
@allure.feature("资产备份")
@allure.severity("normal")
class TestAssetsStatisticThirtySpot:
    r = RedShift()
    base_url = 'http://192.168.10.223:51102'
    user_id = 20221021
    sleep_time = 7
    today_time = TimeUtils().get_current_datetime('D')

    def setup_class(self):
        """
        删除数据
        :return:
        """
        self.r.execute(f"delete from warehouse.assets_statistics_spot_thirty where user_id={self.user_id} "
                       f"and create_time_key='{self.today_time}' ")

    @allure.story('现货30日')
    def test_spot_thirty(self):
        INFO.logger.error('请求时间：' + self.today_time)
        request_result = get(
            url=self.base_url + f'/v3/private/spot/assets/thirty/profitAndLoss?time={self.today_time}').json()
        INFO.logger.info(request_result)
        # 等待数据执行
        sleep(self.sleep_time)
        # 时间
        end_time = TimeUtils.calculate_later_datetime(days=-1)[:10]
        start_time = TimeUtils.calculate_later_datetime(days=-30)[:10]
        INFO.logger.error(f"时间范围：{start_time} - {end_time}")
        # 查询昨日数据
        end_info = self.r.query(f"select * from warehouse.assets_statistics_spot_day "
                                f"where user_id={self.user_id} and create_time_key='{end_time}'")
        try:
            end = end_info[0]['usdt_price']
        except IndexError:
            end = Decimal('0.0')

        # 查询期初数据
        # start_info = self.r.query(f"# select * from warehouse.snapshoot_spot_overview_zero_assets "
        #                           f"where user_id={self.user_id} and create_time_key>='{start_time}' "
        #                           f"order by create_time_key limit 1 ")
        start_info = self.r.query(f"select * from warehouse.snapshoot_spot_overview_zero_assets "
                                  f"where user_id={self.user_id} and create_time_key='{start_time}'")
        try:
            start = start_info[0]['usdt_price']
        except IndexError:
            start = Decimal('0.0')

        # 查询充值数据
        charge_info = self.r.query(f"select sum(in_price) as in_price,sum(out_price) as out_price "
                                   f"from warehouse.net_top_up_day "
                                   f"where user_id={self.user_id} "
                                   f"and create_time_key between '{start_time}' and '{end_time}'")

        if charge_info[0]['in_price'] is None:
            charge_in = Decimal('0.0')
        else:
            charge_in = charge_info[0]['in_price']

        if charge_info[0]['out_price'] is None:
            charge_out = Decimal('0.0')
        else:
            charge_out = charge_info[0]['out_price']
        charge = charge_in - charge_out

        # 查询划转数据
        transfer_info = self.r.query(f"select sum(in_price) as in_price,sum(out_price) as out_price "
                                     f"from warehouse.spot_net_transfer_in_day "
                                     f"where user_id={self.user_id} "
                                     f"and create_time_key between '{start_time}' and '{end_time}'")

        if transfer_info[0]['in_price'] is None:
            transfer_in = Decimal('0.0')
        else:
            transfer_in = transfer_info[0]['in_price']

        if transfer_info[0]['out_price'] is None:
            transfer_out = Decimal('0.0')
        else:
            transfer_out = transfer_info[0]['out_price']
        transfer = transfer_in - transfer_out

        # 充值划转记录输出
        INFO.logger.warning(f"净充值：{charge}")
        INFO.logger.warning(f"净划转：{transfer}")
        INFO.logger.warning(f"划转：{transfer_in}   -   {transfer_out}")

        temp = end - start - charge - transfer
        rate = round_(temp / (start + charge_in + transfer_in) * 100, 14, 2)

        INFO.logger.error(f"盈亏：{temp} >>> 盈亏率：{rate}")

        result_assert = self.r.query(f"select * from warehouse.assets_statistics_spot_thirty "
                                     f"where user_id={self.user_id} and create_time_key='{self.today_time}' "
                                     f"order by create_time desc limit 1")
        if len(result_assert) != 0:
            _profit_and_loss = result_assert[0]['profit_and_loss']
            _profit_and_loss_ratio = result_assert[0]['profit_and_loss_ratio']
            INFO.logger.error(
                f"盈亏：{_profit_and_loss} >>> 盈亏率：{_profit_and_loss_ratio}")
        else:
            _profit_and_loss = 0
            _profit_and_loss_ratio = 0
            INFO.logger.error('没有查到数据')

        if end == Decimal('0.0') or start == Decimal('0.0'):
            INFO.logger.error("变量不匹配跳出执行")

        # 断言
        assert temp == _profit_and_loss
        assert rate == _profit_and_loss_ratio


if __name__ == '__main__':
    pass
