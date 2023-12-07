# _*_ coding: utf-8 _*_
# Time:     2023/12/6 16:13
# Author:   Otter.Lin
# Describe:
from decimal import Decimal

import allure

from utils.logging.log_decorator import INFO
from utils.context_function.time import TimeUtils
from utils.database.mongo_control import MongoDB
from test_case.aliex_spot.account_utils import *
from utils.database.redshift import RedShift


@allure.epic("现货")
@allure.feature("资产备份")
@allure.severity("normal")
class TestSwapNetTransferInDay:
    r = RedShift()
    base_url = 'http://192.168.10.223:51102'
    user_id = 20221021

    @allure.story('合约净划转')
    def test_swap_net_top_up_day(self):
        current_time = TimeUtils.get_current_datetime('D')
        yesterday_time = TimeUtils.calculate_later_datetime(days=-1)[:11] + '00:00:00'
        result = get(url=self.base_url + f'/v3/private/swapNetTransferIn/everyday/save?time={current_time}').json()
        INFO.logger.info(result)

        in_amount = get_transfer_in_amount(self.user_id, yesterday_time, 'swap')
        out_amount = get_transfer_out_amount(self.user_id, yesterday_time, 'swap')

        result = self.r.query(f"select * from warehouse.swap_net_transfer_in_day where user_id={self.user_id}")
        INFO.logger.error(f"M【usdt_price】{in_amount - out_amount}")
        INFO.logger.error(f"D【usdt_price】{result[0]['usdt_price']}")
        INFO.logger.error(f"M入金：{in_amount}")
        INFO.logger.error(f"D入金：{result[0]['in_price']}")
        INFO.logger.error(f"M出金：{out_amount}")
        INFO.logger.error(f"D出金：{result[0]['out_price']}")


if __name__ == '__main__':
    pass
