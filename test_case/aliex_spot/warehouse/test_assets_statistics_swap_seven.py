# _*_ coding: utf-8 _*_
# Time:     2023/11/30 17:02
# Author:   Otter.Lin
# Describe:
from decimal import Decimal
from time import sleep
import allure

from utils.logging.log_decorator import INFO
from utils.context_function.time import TimeUtils
from utils.database.mongo_control import MongoDB
from test_case.aliex_spot.account_utils import *
from utils.database.redshift import RedShift


@allure.epic("现货")
@allure.feature("资产备份")
@allure.severity("normal")
class TestAssetsStatisticsSwapSevenDay:
    r = RedShift()
    base_url = 'http://192.168.10.223:51102'
    user_id = 20221021
    sleep_time = 7
    today_time = TimeUtils().get_current_datetime('D')

    @allure.story('合约7日')
    def test_swap_seven_day(self):
        INFO.logger.error('请求时间：' + self.today_time)
        request_result = get(
            url=self.base_url + f'/v3/private/swap/assets/seven/profitAndLoss?time={self.today_time}').json()
        INFO.logger.info(request_result)
        # 等待数据执行
        sleep(self.sleep_time)
        # 时间
        end_time = TimeUtils.calculate_later_datetime(days=-1)[:10]
        start_time = TimeUtils.calculate_later_datetime(days=-7)[:10]
        INFO.logger.error(f"时间范围：{start_time} - {end_time}")
        # 查询昨日数据
        end_info = self.r.query(f"select * from warehouse.assets_statistics_swap_day "
                                f"where user_id={self.user_id} and create_time_key='{end_time}'")
        try:
            end = end_info[0]['usdt_price']
            position = end_info[0]['position_price']
        except IndexError:
            end = Decimal('0.0')
            position = Decimal('0.0')

        # 查询期初数据
        start_info = self.r.query(f"select * from warehouse.snapshoot_swap_overview_zero_assets "
                                  f"where user_id={self.user_id} and create_time_key>='{start_time}' "
                                  f"order by create_time_key limit 1 ")
        start = start_info[0]['usdt_price']

        # 查询划转数据
        transfer_info = self.r.query(f"select sum(in_price) as in_price,sum(out_price) as out_price "
                                     f"from warehouse.swap_net_transfer_in_day "
                                     f"where user_id={self.user_id} and create_time_key>='{start_time}' and create_time_key<='{end_time}'")
        transfer = transfer_info[0]['in_price'] - transfer_info[0]['out_price']

        temp = end - start - transfer + position
        rate = temp / (start + transfer_info[0]['in_price'])

        INFO.logger.error(f"盈亏：{temp} >>> 盈亏率：{rate}")

        result_assert = self.r.query(f"select * from warehouse.assets_statistics_swap_seven "
                                     f"where user_id={self.user_id} and create_time_key='{self.today_time}' "
                                     f"order by create_time desc limit 1")
        if len(result_assert) != 0:
            INFO.logger.error(
                f"盈亏：{result_assert[0]['profit_and_loss']} >>> 盈亏率：{result_assert[0]['profit_and_loss_ratio']}")
        else:
            INFO.logger.error('没有查到数据')


if __name__ == '__main__':
    pass
