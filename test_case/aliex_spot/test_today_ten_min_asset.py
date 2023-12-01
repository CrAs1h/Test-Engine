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


@allure.epic("现货")
@allure.feature("今日资产10分钟趋势")
@allure.severity("normal")
class TestTodayTenMinAsset:
    # TODO 更换集合名称
    mongo_db = MongoDB('superex', 'assets_statistics_day')

    @allure.story("断言数据准确性")
    def test_spot_backups(self):
        user_id = 20221043
        # 现货
        spot_usdt_amount, spot_btc_amount = get_spot_amount(user_id)
        # 合约
        swap_usdt_amount, swap_btc_amount = get_swap_amount(user_id)
        # 合约未实现盈亏
        swap_earnings_usdt_amount, swap_earnings_btc_amount = get_swap_position_amount(user_id)
        # P2P资产
        p2p_usdt_amount, p2p_btc_amount = get_p2p_amount(user_id)
        # 理财-利息资产
        finance_interest_usdt_amount, finance_interest_btc_amount = get_finance_amount(user_id)
        # 理财-持仓资产
        finance_deposit_usdt_amount, finance_deposit_btc_amount = get_finance_deposit_amount(user_id)
        # ET奖励资产 涵活动赠送的SCS
        et_rewards_usdt_amount, et_rewards_btc_amount = get_et_rewards_amount(user_id)
        # Scs奖励资产
        scs_usdt_amount, scs_btc_amount = get_scs_amount(user_id)

        usdt_total = (spot_usdt_amount + swap_usdt_amount + swap_earnings_usdt_amount + p2p_usdt_amount +
                      finance_deposit_usdt_amount + finance_interest_usdt_amount + et_rewards_usdt_amount +
                      scs_usdt_amount)
        btc_total = (spot_btc_amount + swap_btc_amount + swap_earnings_btc_amount + p2p_btc_amount +
                     finance_deposit_btc_amount + finance_interest_btc_amount + et_rewards_btc_amount + scs_btc_amount)

        INFO.logger.error(f"【USDT】{usdt_total}")
        INFO.logger.error(f"【btc】{btc_total}")

        # 获取当前时间段
        INFO.logger.warning(f"{TimeUtils().get_current_datetime('s')}")
        # 通过user_id 获取用户信息
        mongo_data = self.mongo_db.find_and_sort({"userId": user_id}, ('window_start', -1))

        INFO.logger.error(f"以下为MongoDB查询结果  {mongo_data[0]['window_start']}")
        INFO.logger.error(f"【USDT】   {mongo_data[0]['usdtPrice']}")
        INFO.logger.error(f"【btc】   {mongo_data[0]['btcAmount']}")


if __name__ == '__main__':
    pass
