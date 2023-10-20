# _*_ coding: utf-8 _*_
# Time:     2023/10/16 10:07
# Author:   Otter.Lin
# Describe:
from decimal import Decimal

import allure

from utils.database.model.spot import ModelSpot
from utils.database.model.trade import ModelTrade
from utils.database.model.broker_rebate import ModelBrokerRebate
from utils.database.model.broker import ModelBroker
from utils.database.model.user_center import ModelUserCenter
from utils.database.model.broker_withdraw import ModelBrokerWithDraw

from utils.logging.log_decorator import INFO


@allure.epic("APP")
@allure.feature("返佣")
@allure.severity("blocker")
class TestRebate:
    _mt = ModelTrade()
    _mbr = ModelBrokerRebate()
    _mb = ModelBroker()
    _mbs = ModelSpot()
    _muc = ModelUserCenter()
    _mbw = ModelBrokerWithDraw()

    user_id = None
    order_list = list()
    rebate_system = None

    @classmethod
    def setup_class(cls):
        pass

    @allure.story("链上交易统计")
    def test_rebate(self):
        pass
