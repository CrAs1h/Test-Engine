# _*_ coding: utf-8 _*_
# Time:     2023/11/30 17:02
# Author:   Otter.Lin
# Describe:
import allure

from utils.context_function.time import TimeUtils
from test_case.aliex_spot.account_utils import *
from utils.database.redshift import RedShift
from time import sleep


@allure.epic("现货")
@allure.feature("资产备份")
@allure.severity("normal")
class TestAssetsStatisticsWalletDay:
    r = RedShift()
    base_url = 'http://192.168.10.223:51102'
    user_id = 20221021
    sleep_time = 7
    today_time = TimeUtils().get_current_datetime('D')
    # todo 这个时间需要一直往前推
    # todo 这个时间需要一直往前推
    # todo 这个时间需要一直往前推
    time = '2023-12-25'

    @allure.story('钱包、现货、合约期末每日')
    def test_wallet_day(self):
        INFO.logger.error('请求时间：' + self.today_time)
        request_result = get(
            url=self.base_url + f'/v3/private/wallet/assets/everyday/profitAndLoss?time={self.time}').json()
        INFO.logger.info(request_result)
        sleep(self.sleep_time)

        # 获取数据库资产数据
        swap_position = get_swap_position_amount(self.user_id)[0]
        # 这里要提出盈亏，以免重复计算
        wallet = get_wallet_account(self.user_id) - swap_position
        spot = get_current_spot_account(self.user_id)[0]
        swap = get_swap_amount(self.user_id)[0]

        # 断言数据
        wallet_data = self.r.query(
            f"select * from warehouse.assets_statistics_wallet_day where user_id={self.user_id} and create_time_key={self.time}")
        spot_data = self.r.query(
            f"select * from warehouse.assets_statistics_spot_day where user_id={self.user_id} and create_time_key={self.time}")
        swap_data = self.r.query(
            f"select * from warehouse.assets_statistics_swap_day where user_id={self.user_id} and create_time_key={self.time}")

        try:
            INFO.logger.info(f"【钱包】{wallet}，【钱包，盈亏】{swap_position}")
            INFO.logger.error(f"【钱包】{wallet_data[0]['usdt_price']}，【钱包，盈亏】{wallet_data[0]['position_price']}")
        except (IndexError, KeyError):
            INFO.logger.error("【钱包无数据】")
        try:
            INFO.logger.info(f"【现货】{spot}")
            INFO.logger.error(f"【现货】{spot_data[0]['usdt_price']}")
        except (IndexError, KeyError):
            INFO.logger.error("【现货无数据】")
        try:
            INFO.logger.info(f"【合约】{swap}，【合约，盈亏】{swap_position}")
            INFO.logger.error(f"【合约】{swap_data[0]['usdt_price']}，【合约，盈亏】{swap_data[0]['position_price']}")
        except (IndexError, KeyError):
            INFO.logger.error("【合约无数据】")


if __name__ == '__main__':
    pass
