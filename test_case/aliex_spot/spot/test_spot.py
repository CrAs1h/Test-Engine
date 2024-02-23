# _*_ coding: utf-8 _*_
# Time:     2024/2/19 16:59
# Author:   Otter.Lin
# Describe:
import allure

from model.superex_trade import SuperexTrade
from utils.database.impala import Impala
from utils.database.redis import RedisUtils
from utils.context_function.calculate import Calculate


@allure.severity("critical")
class TestSpot:
    r = RedisUtils()
    imp = Impala('ods')
    time = '2024-02-18 00:00:00'

    def test_spot_order(self):
        _list = SuperexTrade.spot_order(create_time=f">'{self.time}'", order_by='create_time desc', limit='10')
        for item in _list:
            symbol = item['symbol']
            trade_total = item['trade_total']
            trade_number = item['trade_number']
            left, right = str(symbol).split('_')
            if right == 'usdt':
                usdt = Calculate().change_usdt_amount(trade_total, left)
            else:
                usdt = Calculate().change_usdt_amount(trade_number, left)

            _sql = (f"select * from ods_superex_trade_spot_order where id={item['id']}")
            result = self.imp.query(_sql, is_print=True)
            print(result)
            assert usdt == result[0]['trade_total_usdt']

    def test_spot_order_record(self):
        _list = SuperexTrade.spot_order_record(create_time=f">'{self.time}'", order_by='create_time desc', limit='10')
        for item in _list:
            total = item['total']
            total_currency = item['total_currency']
            fee = item['fee']
            fee_currency = item['fee_currency']
            total_usdt = Calculate().change_usdt_amount(total, total_currency)
            fee_usdt = Calculate().change_usdt_amount(fee, fee_currency)

            _sql = (f"select * from ods_superex_trade_spot_order_record where id={item['id']}")
            result = self.imp.query(_sql, is_print=True)
            assert total_usdt == result[0]['total_usdt']
            assert fee_usdt == result[0]['fee_usdt']

    def test_spot_finance(self):
        _list = SuperexTrade.spot_finance_record(create_time=f">'{self.time}'", order_by='create_time desc', limit='10')
        for item in _list:
            amount = item['amount']
            currency = item['currency']
            usdt = Calculate().change_usdt_amount(amount, currency)

            _sql = (f"select * from ods_superex_trade_spot_finance_record where id={item['id']}")
            result = self.imp.query(_sql, is_print=True)
            assert usdt == result[0]['amount_usdt']

    def test_swap_order(self):
        _list = SuperexTrade.swap_front_order(order_by='create_time desc', limit='10')
        for item in _list:
            total = item['trade_total']
            fee = item['fee']
            left, right = str(item['symbol']).split('_')

            total_usdt = total * 1
            fee_usdt = fee * 1
            _sql = (f"select * from ods_superex_trade_swap_front_order where id={item['id']} ")
            result = self.imp.query(_sql, is_print=True)
            assert total_usdt == result[0]['trade_total_usdt']
            assert fee_usdt == result[0]['fee_usdt']

    def test_swap_order_record(self):
        _list = SuperexTrade.swap_front_order_record(create_time=f">'{self.time}'", order_by='create_time desc',
                                                     limit='10')
        for item in _list:
            left, right = str(item['symbol']).split('_')
            if left == 'btc':
                total = item['trade_volume'] * 100
            else:
                total = item['trade_volume'] * 10
            fee = item['fee']
            fee_currency = item['fee_currency']

            total_usdt = total * 1
            fee_usdt = fee * 1

            _sql = (f"select * from ods_superex_trade_swap_front_order_record where id={item['id']} ")
            result = self.imp.query(_sql, is_print=True)
            assert total_usdt == result[0]['trade_total_usdt']
            assert fee_usdt == result[0]['fee_usdt']

    def test_swap_finance_record(self):
        _list = SuperexTrade.swap_front_finance_record(create_time=f">'{self.time}'", order_by='create_time desc',
                                                       limit='10')
        for item in _list:
            total = item['amount']
            currency = item['currency']

            total_usdt = Calculate().change_usdt_amount(total, currency)

            _sql = (f"select * from ods_superex_trade_swap_front_finance_record where id={item['id']} ")
            result = self.imp.query(_sql, is_print=True)
            assert total_usdt == result[0]['amount_usdt']
