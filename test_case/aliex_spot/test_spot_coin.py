# _*_ coding: utf-8 _*_
# Time:     2023/12/1 17:57
# Author:   Otter.Lin
# Describe:
from decimal import Decimal, DivisionByZero
from datetime import datetime

import allure
import pytest

from model.superex_trade import SuperexTrade
from utils.database.mongo_control import MongoDB
from test_case.aliex_spot.account_utils import *
from utils.context_function.time import TimeUtils


@allure.epic("现货")
@allure.feature("盈亏分析")
@allure.severity("critical")
class TestSpotCoinIncome:
    user_id = 20220984
    currency = 'btc'
    # todo 未完成

    # @pytest.mark.skip
    @allure.story("累计盈亏")
    def test_spot_coin_earnings(self):
        charge_order = SuperexTrade.user_currency_order(user_id=self.user_id, currency=self.currency, type=1, status=4)
        spot_order = SuperexTrade.spot_order_record(user_id=self.user_id, )
        print(charge_order)

    @pytest.mark.skip
    @allure.story("累计盈亏率")
    def test_spot_today_earnings_ratio(self):
        # todo 期初
        try:
            start_usdt_amount = self.mongo_db.find({"userId": self.user_id, "window_start": self.today_time_dt})
            if len(start_usdt_amount) > 0:
                start_usdt_amount = Decimal(str(start_usdt_amount[0]['usdtPrice']))
            else:
                start_usdt_amount = Decimal('0.0')
        except KeyError:
            start_usdt_amount = Decimal('0.0')
            INFO.logger.error('没有初期数据，请核实')
        # 充值
        charge_amount = get_charge_amount(self.user_id, create_time=self.today_time)
        # 转入
        transfer_in = get_transfer_in_amount(self.user_id, create_time=self.today_time, transfer_type='spot')

        # 盈亏率
        try:
            today_earnings_ratio = self.today_earnings / (start_usdt_amount + charge_amount + transfer_in)
            INFO.logger.error(f"今日盈亏率：{today_earnings_ratio * Decimal('100.00')}")
        except DivisionByZero:
            INFO.logger.error('除数为0')
            INFO.logger.error(f'今日盈亏率：0')


if __name__ == '__main__':
    pass
