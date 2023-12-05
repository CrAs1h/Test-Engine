# _*_ coding: utf-8 _*_
# Time:     2023/11/30 17:02
# Author:   Otter.Lin
# Describe:
from decimal import Decimal

import allure

from utils.logging.log_decorator import INFO
from utils.context_function.time import TimeUtils
from utils.database.mongo_control import MongoDB
from test_case.aliex_spot.account_utils import *
from utils.database.redshift import RedShift


# todo 未完成

@allure.epic("现货")
@allure.feature("资产备份")
@allure.severity("normal")
class TestAssetsStatisticsWalletThirtyDay:
    r = RedShift()

    @allure.story('钱包30日')
    def test_wallet_thirty_day(self):
        user_id = 20221043
        wallet_account = get_wallet_account(user_id)
        swap_earnings_usdt_amount = get_swap_position_amount(user_id)[0]
        wallet_account -= swap_earnings_usdt_amount
        INFO.logger.error(f"【USDT】{wallet_account}")
        INFO.logger.error(f"【未实现盈亏】{swap_earnings_usdt_amount}")
        current_time = TimeUtils().get_current_datetime('D')

        result = self.r.query(f"select * from warehouse.assets_statistics_wallet_day "
                              f"where user_id={user_id} and create_time_key='{current_time}'")
        result = self.r.query(f"select * from warehouse.assets_statistics_wallet_thirty "
                              f"where user_id={user_id} and create_time_key='{current_time}'")
        INFO.logger.error(f"【usdt_price】{result[0]['usdt_price']}")
        INFO.logger.error(f"【position_price】{result[0]['position_price']}")
        assert wallet_account == result[0]['usdt_price']
        assert swap_earnings_usdt_amount == result[0]['position_price']


if __name__ == '__main__':
    pass
