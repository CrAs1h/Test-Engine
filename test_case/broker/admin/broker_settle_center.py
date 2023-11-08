# _*_ coding: utf-8 _*_
# Time:     2023/11/7 15:06
# Author:   Otter.Lin
# Describe:
from decimal import Decimal

import allure
import pytest

from utils.database.redis_control import RedisHandler
from utils.database.model.broker import ModelBroker
from utils.logging.log_decorator import INFO


@allure.epic("ADMIN")
@allure.feature("代理商返佣")
@allure.severity("代理商结算中心")
class TestBrokerSettleCenter:
    r = RedisHandler()
    mb = ModelBroker()
    coin_price_list = None

    @allure.story("代理商结算中心")
    def test_broker_settle_center_list(self):
        _list = dict()
        result = self.mb.get_broker_settle_center_list()
        for item in result:
            _list[item['user_id']] = {
                "name": item['name'],
                "withdraw": Decimal('0.0'),
                "settle": Decimal('0.0'),
                "pending": Decimal('0.0'),
                "total": Decimal('0.0')
            }
        for item in result:
            if item['currency'] != 'usdt':
                # 去 redis 拿当前现价
                coin_price = Decimal(eval(self.r.get_hget('spot:new:price', item['currency'] + '_usdt'))['price'])
                _list[item['user_id']]['total'] = _list[item['user_id']]['total'] + item['total'] * coin_price
                _list[item['user_id']]['withdraw'] = _list[item['user_id']]['withdraw'] + item[
                    'withdrawal'] * coin_price
                _list[item['user_id']]['settle'] = _list[item['user_id']]['settle'] + item['settled'] * coin_price
                _list[item['user_id']]['pending'] = _list[item['user_id']]['pending'] + item['pending'] * coin_price
            else:
                _list[item['user_id']]['total'] = _list[item['user_id']]['total'] + item['total']
                _list[item['user_id']]['withdraw'] = _list[item['user_id']]['withdraw'] + item['withdrawal']
                _list[item['user_id']]['settle'] = _list[item['user_id']]['settle'] + item['settled']
                _list[item['user_id']]['pending'] = _list[item['user_id']]['pending'] + item['pending']
        print(_list)


if __name__ == '__main__':
    pytest.main([
        'test_v3_public_finance_product.py',
        '-s',
        '-W',
        'ignore:Module already imported:pytest.PytestWarning'
    ])
