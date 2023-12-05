# _*_ coding: utf-8 _*_
# Time:     2023/12/1 10:09
# Author:   Otter.Lin
# Describe:
from decimal import Decimal

from utils.database.redis import RedisUtils


class Calculate:
    def __init__(self):
        self._r = RedisUtils()

    def change_usdt_amount(self, amount, currency):
        if currency != 'usdt':
            return amount * Decimal(str(self._r.get_usdt_price(currency + '_usdt')))
        else:
            return amount

    # def change_btc_amount(self, amount, currency):
    #     if currency not in ['btc', 'usdt']:
    #         btc_price = Decimal(str(RedisUtils().get_usdt_price(currency + '_btc')))
    #         if btc_price == 0:
    #             change_amount = amount * Decimal(str(self._r.get_usdt_price(currency + '_usdt')))
    #             return change_amount / Decimal(str(self._r.get_usdt_price('btc_usdt')))
    #         else:
    #             return amount * Decimal(str(self._r.get_usdt_price(currency + '_btc')))
    #     elif currency == 'btc':
    #         return amount
    #     elif currency == 'usdt':
    #         return amount / Decimal(str(self._r.get_usdt_price('btc_usdt')))
    #     else:
    #         raise ValueError('error')

    def change_btc_amount(self, amount, currency):
        if currency not in ['btc', 'usdt']:
            btc_price = Decimal(str(RedisUtils().get_usdt_price(currency + '_btc')))
            if btc_price == 0:
                change_amount = amount * Decimal(str(self._r.get_usdt_price(currency + '_usdt')))
                return change_amount / Decimal(str(self._r.get_usdt_price('btc_usdt')))
            else:
                return amount * Decimal(str(self._r.get_usdt_price(currency + '_btc')))
        elif currency == 'btc':
            return amount
        if currency == 'btc':
            return amount / Decimal(str(self._r.get_usdt_price('btc_usdt')))
        else:
            raise ValueError('error')