# _*_ coding: utf-8 _*_
# Time:     2023/12/1 17:57
# Author:   Otter.Lin
# Describe:
from decimal import Decimal

import allure
from requests import get

from model.superex_trade import SuperexTrade
from model.superex_otc import SuperexOtc
from model.superex_activity import SuperexActivity
from model.superex_finance import SuperexFinance
from model.superex_resource import SuperexResource

from utils.logging.log_decorator import INFO
from utils.context_function.calculate import Calculate
from utils.context_function.time import TimeUtils
from utils.database.mongo_control import MongoDB
from test_case.aliex_spot.account_utils import *


@allure.epic("现货")
@allure.feature("今日盈亏")
@allure.severity("normal")
class TestSpotTodayIncome:
    base_url = 'http://swap.test.svc.cluster.local'
    # TODO 更换集合名称
    mongo_db = MongoDB('superex', 'assets_statistics_day')
    user_id = 20221043

    @allure.story("今日盈亏")
    def test_spot_backups(self):
        # 期末
        end_usdt_amount = get_current_spot_account(self.user_id)
        # todo 期初
        start_usdt_amount = ''

    @allure.story("今日盈亏率")
    def test_spot_backups(self):
        pass
