# _*_ coding: utf-8 _*_
# Time:     2023/10/10 10:42
# Author:   Otter.Lin
# Describe:
from decimal import Decimal

import allure
import pytest

from utils.database.redis_control import RedisHandler
from utils.database.model.broker import ModelBroker
from utils.logging.log_decorator import INFO


@allure.epic("代理商")
@allure.feature("ADMIN - 资金记录")
@allure.severity("blocker")
class TestUserManage:
    r = RedisHandler()
    mb = ModelBroker()
    coin_price_list = None

    @classmethod
    def setup_class(cls):
        pass

    def setup_method(self):
        pass

    @allure.story("冲正记录")
    def test_user_money_log(self):
        """
        trade_type:  1 合约  2 现货
        money_type:  类型：1.增加预估佣金 2.预估到余额 3.提现 4.提现失败 5.冲正  6.手动添加 7.手动扣减'
        # TODO 没有写断言，只是测试工具
        """
        data_list = self.mb.get_user_money_log(trade_type=1, money_type=(5, 7))
        self.calculator(data_list)

    def calculator(self, data_list):
        sum = 0
        for data in data_list:
            withdrawal = 0
            if data['currency'] != 'usdt':
                # 去 redis 拿当前现价
                coin_price = eval(self.r.get_hget('spot:new:price', data['currency'] + '_usdt'))['price']
                withdrawal = data['withdrawal'] * Decimal(str(coin_price))

            sum += withdrawal
        INFO.logger.info(f'预估佣金：{sum}')

    def teardown_method(self):
        pass

    @classmethod
    def teardown_class(cls):
        pass


if __name__ == '__main__':
    pytest.main([
        'test_v3_public_finance_product.py',
        '-s',
        '-W',
        'ignore:Module already imported:pytest.PytestWarning'
    ])
