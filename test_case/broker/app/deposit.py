# _*_ coding: utf-8 _*_
# Time:     2023/10/19 10:07
# Author:   Otter.Lin
# Describe:


from time import sleep
from decimal import Decimal

from json import dumps
from requests import post
import allure
import pytest

from utils.database.model.spot import ModelSpot
from utils.database.model.otc import ModelOtc
from utils.database.model.trade import ModelTrade
from utils.logging.log_decorator import INFO


@allure.epic("APP")
@allure.feature("返佣")
@allure.severity("blocker")
class TestDeposit:
    _mt = ModelTrade()
    _mo = ModelOtc()

    base_url = 'http://192.168.10.215:51035'
    headers = {'Content-Type': 'application/json'}

    order_list = list()
    # 确定返佣系统，是代理商还是常规返佣
    rebate_system = None

    @classmethod
    def setup_class(cls):
        # 这是交易者的ID ,即下级
        cls.lower_user_id = 20221044
        # 1，P2P；2，链上交易和重置
        cls._type = 1

    @allure.story("返佣断言")
    def test_deposit(self):
        """
        只用把买卖的类型都测，单次只测一方，也就是两个类型的消息
        step: 获取交易数据
        step: 确定是代理商系统还是常规系统返佣
        step: 获取用户代理系统和常规返佣的资产
        step: 获取用户邀请码比例
        step: 判断上级是否开启合约交易
        step: 确定返佣返现金额，断言用户资产
        todo 没有断言累计收益
        todo 没有断言报表
        :return:
        """
        if self._type == 1:
            TestDeposit.order_list = self._mo.get_otc_order_detail(self.lower_user_id)
        else:
            TestDeposit.order_list = self._mt.get_user_currency_order(self.lower_user_id)

        self.send_mq()

    def send_mq(self):
        """
        模拟队列发送请求
        :return:
        """
        if self._type == 1:
            for item in self.order_list:
                # otc_order
                one = dict()
                one['id'] = item['id']
                one['userId'] = item['user_id']
                one['orderId'] = item['order_id']
                one['userId'] = item['user_id']
                one['amount'] = str(item['amount'])
                one['actualAmount'] = str(item['actual_amount'])
                one['currency'] = str(item['currency'])
                one['fee'] = str(item['fee'])
                one['fee_ratio'] = str(item['fee_ratio'])
                one['tradeType'] = str(item['trade_type'])
                one['isMerchant'] = item['is_merchant']
                # P2P 做为购买方

                # 发送请求
                INFO.logger.warning(one)
                result = post(url=self.base_url + '/v3/public/p2p-test', data=dumps(one), headers=self.headers)
                INFO.logger.warning(result.json())

        else:
            for item in self.order_list:
                # user_currency_order
                one = dict()
                one['id'] = item['id']
                one['userId'] = item['user_id']
                one['currencyChainId'] = item['currency_chain_id']
                one['protocol'] = item['protocol']
                one['currency'] = item['currency']
                one['fromAddress'] = item['from_address']
                one['toAddress'] = item['to_address']
                one['txId'] = item['tx_id']
                one['amount'] = str(item['amount'])
                one['fee'] = str(item['fee'])
                one['gas'] = str(item['gas'])
                one['total'] = str(item['total'])
                one['type'] = item['type']
                one['status'] = item['status']
                one['isException'] = item['is_exception']
                one['inflowMin'] = str(item['inflow_min'])
                one['confirmationAmount'] = item['confirmation_amount']
                one['blockTime'] = str(item['block_time'])
                one['rejectReason'] = item['reject_reason']
                one['tokenId'] = item['token_id']
                # 1\11
                # 发送请求
                INFO.logger.warning(one)
                result = post(url=self.base_url + '/v3/public/order-test', data=dumps(one), headers=self.headers)
                INFO.logger.warning(result.json())

        # 等待队列相应
        sleep(3)
