# _*_ coding: utf-8 _*_
# Time:     2023/11/30 17:02
# Author:   Otter.Lin
# Describe:
import allure
from time import sleep
from test_case.aliex_spot.account_utils import *
from utils.context_function.time import TimeUtils
from utils.database.redshift import RedShift


@allure.epic("现货")
@allure.feature("资产备份")
@allure.severity("normal")
class TestAssetsStatisticSevenSpotDay:
    r = RedShift()
    base_url = 'http://192.168.10.223:51102'
    user_id = 20221021
    sleep_time = 7
    today_time = TimeUtils().get_current_datetime('D')

    @allure.story('现货7日')
    def test_spot_seven_day(self):
        INFO.logger.error('请求时间：' + self.today_time)
        request_result = get(
            url=self.base_url + f'/v3/private/spot/assets/seven/profitAndLoss?time={self.today_time}').json()
        INFO.logger.info(request_result)
        # 等待数据执行
        sleep(self.sleep_time)
        # 时间
        end_time = TimeUtils.calculate_later_datetime(days=-1)[:10]
        start_time = TimeUtils.calculate_later_datetime(days=-7)[:10]
        INFO.logger.error(f"时间范围：{start_time} - {end_time}")
        # 查询昨日数据
        end_info = self.r.query(f"select * from warehouse.assets_statistics_spot_day "
                                f"where user_id={self.user_id} and create_time_key='{end_time}'")
        try:
            end = end_info[0]['usdt_price']
        except IndexError:
            end = Decimal('0.0')

        # 查询期初数据
        start_info = self.r.query(f"select * from warehouse.snapshoot_spot_overview_zero_assets "
                                  f"where user_id={self.user_id} and create_time_key='{start_time}' limit 1 ")
        try:
            start = Decimal('0.0')
        except IndexError:
            start = start_info[0]['usdt_price']

        # 查询充值数据
        charge_info = self.r.query(f"select sum(in_price) as in_price,sum(out_price) as out_price "
                                   f"from warehouse.net_top_up_day "
                                   f"where user_id={self.user_id} and create_time_key>='{start_time}'")
        charge = charge_info[0]['in_price'] - charge_info[0]['out_price']

        # 查询划转数据
        transfer_info = self.r.query(f"select sum(in_price) as in_price,sum(out_price) as out_price"
                                     f" from warehouse.spot_net_transfer_in_day "
                                     f"where user_id={self.user_id} and create_time_key>='{start_time}'")
        if transfer_info[0]['in_price'] is None:
            transfer_in = Decimal('0.0')
        else:
            transfer_in = transfer_info[0]['in_price']

        if transfer_info[0]['out_price'] is None:
            transfer_out = Decimal('0.0')
        else:
            transfer_out = transfer_info[0]['out_price']
        transfer = transfer_in - transfer_out

        temp = end - start - charge - transfer
        rate = temp / (start + charge_info[0]['in_price'] + transfer_in) * 100

        INFO.logger.error(f"盈亏：{temp} >>> 盈亏率：{rate}")

        result_assert = self.r.query(f"select * from warehouse.assets_statistics_spot_seven "
                                     f"where user_id={self.user_id} and create_time_key='{self.today_time}' "
                                     f"order by create_time desc limit 1")
        if len(result_assert) != 0:
            INFO.logger.error(
                f"盈亏：{result_assert[0]['profit_and_loss']} >>> 盈亏率：{result_assert[0]['profit_and_loss_ratio']}")
        else:
            INFO.logger.error('没有查到数据')


if __name__ == '__main__':
    pass
