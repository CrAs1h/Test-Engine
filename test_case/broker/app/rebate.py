# _*_ coding: utf-8 _*_
# Time:     2023/10/12 9:41
# Author:   Otter.Lin
# Describe:
from decimal import Decimal

import allure

from utils.database.model.spot import ModelSpot
from utils.database.model.broker_withdraw import ModelBrokerWithDrawInit, ModelBrokerWithDraw
from utils.database.model.broker import ModelBroker
from utils.logging.log_decorator import INFO


@allure.epic("APP")
@allure.feature("返佣")
@allure.severity("blocker")
class TestRebate:
    _mbwi = ModelBrokerWithDrawInit()
    _mbw = ModelBrokerWithDraw()
    _mb = ModelBroker()
    _mbs = ModelSpot()
    _user_id = None

    @classmethod
    def setup_class(cls):
        cls._user_id = 20220958
        # 1，合约；2，现货
        cls._transaction_type = 2
        cls.order_id = 332188213397422080

    def setup_method(self):
        self._mbwi.init_user_assets(self._user_id, '1')
        self._mbwi.init_normal_user_assets(self._user_id, '1.1')

    @allure.story("提現斷言")
    def test_withdraw(self):
        """
        只用把买卖的类型都测，单次只测一方，也就是两个类型的消息
        step1: 获取用户代理系统和常规返佣的资产
        # todo 获取用户邀请码比例
        # todo 获取代理商状态
        step2: 交易【等吃完】
        step3:

        :return:
        """
