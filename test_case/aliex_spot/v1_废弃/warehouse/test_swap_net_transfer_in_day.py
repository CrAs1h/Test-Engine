# _*_ coding: utf-8 _*_
# Time:     2023/12/6 16:13
# Author:   Otter.Lin
# Describe:
import allure

from test_case.aliex_spot.account_utils import *
from utils.context_function.calculate import round_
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
        yesterday_time = TimeUtils.calculate_later_datetime(days=-1)[:11]
        result = get(url=self.base_url + f'/v3/private/swapNetTransferIn/everyday/save?time={current_time}').json()
        INFO.logger.info(result)

        in_amount = get_transfer_in_amount(self.user_id, yesterday_time, 'swap', is_yesterday=True)
        out_amount = get_transfer_out_amount(self.user_id, yesterday_time, 'swap', is_yesterday=True)

        result = self.r.query(f"select * from warehouse.swap_net_transfer_in_day "
                              f"where user_id={self.user_id} and create_time_key='{yesterday_time}'")
        in_out = in_amount - out_amount
        INFO.logger.error(f"M【usdt_price】{in_out}")
        INFO.logger.error(f"D【usdt_price】{result[0]['usdt_price']}")
        INFO.logger.error(f"M入金：{in_amount}")
        INFO.logger.error(f"D入金：{result[0]['in_price']}")
        INFO.logger.error(f"M出金：{out_amount}")
        INFO.logger.error(f"D出金：{result[0]['out_price']}")

        # 保留 10 位小数
        assert round_(in_out, 10, 2) == result[0]['usdt_price']
        assert round_(in_amount, 10, 2) == result[0]['in_price']
        assert round_(out_amount, 10, 2) == result[0]['out_price']


if __name__ == '__main__':
    pass
