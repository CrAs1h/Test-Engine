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
from utils.database.redis_control import RedisHandler
from datetime import datetime


@allure.epic("APP")
@allure.feature("返佣")
@allure.severity("blocker")
class TestDeposit:
    _mt = ModelTrade()
    _mo = ModelOtc()
    _r = RedisHandler()
    redis_key = 'spot:new:price:copy'

    base_url = 'http://192.168.10.215:51035'
    headers = {'Content-Type': 'application/json'}

    order_list = list()
    # 确定返佣系统，是代理商还是常规返佣
    rebate_system = None

    @classmethod
    def setup_class(cls):
        # 这是交易者的ID ,即下级
        cls.lower_user_id = 20221082
        # 1，P2P；2，链上交易和重置
        cls._type = 2
        # 测试账号,没有上级
        # notop_0001@gmail.com
        # 20221082
        # 20221044

    @allure.story("返佣断言")
    def test_deposit(self):
        """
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

                if item['currency'] != 'usdt':
                    # 去 redis 拿当前现价
                    coin_price = eval(self._r.get_hget(self.redis_key, item['currency'] + '_usdt'))['price']
                    amount = item['actual_amount'] * Decimal(str(coin_price))
                else:
                    amount = item['actual_amount']
                INFO.logger.error(amount)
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
                if item['currency'] != 'usdt':
                    # 去 redis 拿当前现价
                    coin_price = eval(self._r.get_hget(self.redis_key, item['currency'] + '_usdt'))['price']
                    amount = item['amount'] * Decimal(str(coin_price))
                else:
                    amount = item['amount']
                INFO.logger.warning(amount)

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

                if isinstance(item['inflow_min'], Decimal):
                    one['inflowMin'] = str(item['inflow_min'])
                else:
                    one['inflowMin'] = item['inflow_min']
                one['confirmationAmount'] = item['confirmation_amount']
                if isinstance(item['block_time'], datetime):
                    one['blockTime'] = str(item['block_time'])
                else:
                    one['blockTime'] = item['block_time']
                one['rejectReason'] = item['reject_reason']
                one['tokenId'] = item['token_id']
                # 1\11
                # 发送请求
                INFO.logger.warning(dumps(one))
                result = post(url=self.base_url + '/v3/public/order-test', data=dumps(one), headers=self.headers)
                INFO.logger.warning(result.json())

        # 等待队列相应
        sleep(3)
