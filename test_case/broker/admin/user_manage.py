# _*_ coding: utf-8 _*_
# Time:     2023/10/8 14:42
# Author:   Otter.Lin
# Describe:
from decimal import Decimal

import allure
import pytest

from utils.database.redis_control import RedisHandler
from utils.database.model.broker import ModelBroker
from utils.logging.log_decorator import INFO


@allure.epic("代理商")
@allure.feature("ADMIN - 用户管理")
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

    @allure.story("提现数量")
    def test_user_spot_data(self):
        """
        # TODO 没有写断言，只是测试工具
        :return:
        """
        data_list = self.mb.get_user_assets(user_id=1001, trade_type=1)
        self.calculator(data_list)

    @allure.story("单个用户合约数据比较")
    def test_user_swap_data(self):
        """
        # TODO 没有写断言，只是测试工具
        :return:
        """
        data_list = self.mb.get_user_assets(user_id=1001, trade_type=2)
        self.calculator(data_list)

    @allure.story("所有代理商合约数据看板")
    def test_swap_data(self):
        """
        # TODO 没有写断言，只是测试工具
        :return:
        """
        data_list = self.mb.get_user_assets_all(trade_type=1)
        self.calculator(data_list)

    @allure.story("所有代理商现货数据看板")
    def test_spot_data(self):
        """
        # TODO 没有写断言，只是测试工具
        :return:
        """
        data_list = self.mb.get_user_assets_all(trade_type=2)
        self.calculator(data_list)

    def calculator(self, data_list):
        withdrawal_sum = 0
        settled_sum = 0
        pending_sum = 0
        for data in data_list:
            withdrawal = data['withdrawal']
            settled = data['settled']
            pending = data['pending']
            if data['currency'] != 'usdt':
                # 去 redis 拿当前现价
                coin_price = eval(self.r.get_hget('spot:new:price', data['currency'] + '_usdt'))['price']
                withdrawal = data['withdrawal'] * Decimal(str(coin_price))
                settled = data['settled'] * Decimal(str(coin_price))
                pending = data['pending'] * Decimal(str(coin_price))
            withdrawal_sum += withdrawal
            settled_sum += settled
            pending_sum += pending
        INFO.logger.info(f'已提现金额：{withdrawal_sum}')
        INFO.logger.info(f'剩余可提现金额：{settled_sum}')
        INFO.logger.info(f'预估佣金：{pending_sum}')
        return withdrawal_sum, settled_sum, pending_sum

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
