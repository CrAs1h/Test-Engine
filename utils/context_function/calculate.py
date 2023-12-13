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
        if currency == 'btc':
            return amount
        else:
            if currency == 'usdt':
                return amount / Decimal(str(self._r.get_usdt_price('btc_usdt')))
            else:
                change_amount = amount * Decimal(str(self._r.get_usdt_price(currency + '_usdt')))
                return change_amount / Decimal(str(self._r.get_usdt_price('btc_usdt')))


def _round(number: (Decimal, float), _round: int, _type: int = 1):
    """
    小数精度处理工具类
    :param number:
    :param _round:
    :param _type: 1：四舍五入  2：截取   3：向上取整
    :return:
    """
    # 保留的小数位
    _format = "{:." + str(_round) + "f}"
    if _round <= 0:
        raise ValueError('round 应该大于0')

    if isinstance(number, Decimal) or isinstance(number, float):
        if _type == 1:
            return Decimal(_format.format(number))
        elif _type == 2:
            temp = str(number).split('.')
            left = temp[0]
            right = temp[1]
            return Decimal(f"{left}.{right[:_round]}")
        elif _type == 3:
            temp = '0.'
            for _ in range(0, _round):
                temp += '0'
            temp += '9'

            temp = str(Decimal(number) + Decimal(temp)).split('.')
            left = temp[0]
            right = temp[1]
            return Decimal(f"{left}.{right[:_round]}")
    else:
        raise ValueError('number error')


if __name__ == '__main__':
    print(_round(Decimal('6545.278109162872000000000000'), 10, 3))
