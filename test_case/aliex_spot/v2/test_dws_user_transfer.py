# _*_ coding: utf-8 _*_
# Time:     2024/1/16 11:51
# Author:   Otter.Lin
# Describe:
import allure

from utils.context_function.calculate import round_
from test_case.aliex_spot.account_utils import *
from utils.database.impala import Impala
from utils.context_function.time import TimeUtils


@allure.epic("现货")
@allure.feature("资产备份")
@allure.severity("normal")
class TestSpotNetTransferInDay:
    hot_user = Impala('ods').query("select user_id from ods_superex_big_data_user_hotspot")
    today = TimeUtils().get_now_time('D')
    yesterday = TimeUtils().calculate_time(time_format='D', days=-1)

    def setup_class(self):
        INFO.logger.info(f"今日：{self.today}     昨日：{self.yesterday}")

    @allure.story('现货净划转')
    def test_net_top_up_day(self):
        """
        type 1:现货净划入2:合约净划入3:充值类'
        ods_superex_trade_transfer_order
        ods_superex_trade_user_currency_order
        :return:
        """
        in_amount = get_transfer_in_amount(self.user_id, '', 'spot', is_yesterday=True)
        out_amount = get_transfer_out_amount(self.user_id, '', 'spot', is_yesterday=True)

        result = self.r.query(f"select * from warehouse.spot_net_transfer_in_day "
                              f"where user_id={self.user_id} ")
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
