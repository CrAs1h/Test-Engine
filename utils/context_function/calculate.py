# _*_ coding: utf-8 _*_
# Time:     2023/12/1 10:09
# Author:   Otter.Lin
# Describe:
from decimal import Decimal

from model.superex_big_data import SuperexBigData
from utils.database.redis import RedisUtils


class Calculate:
    def __init__(self):
        self._r = RedisUtils()

    def change_free_spot_usdt_amount(self, amount, currency_id: str):
        if currency_id != '1':
            price = str(self._r.get_free_spot_usdt_price(currency_id))
            return amount * Decimal(price)
        else:
            return amount

    def change_free_spot_btc_amount(self, amount, currency_id):
        if currency_id != '1':
            change_amount = amount * Decimal(str(self._r.get_free_spot_usdt_price(currency_id)))
            return change_amount / Decimal(str(self._r.get_usdt_price('btc_usdt')))
        else:
            return amount / Decimal(str(self._r.get_usdt_price('btc_usdt')))

    def change_usdt_amount(self, amount, currency: str):
        """
        把币种转成USDT,价格来自 REDIS
        :param amount:
        :param currency:
        :return:
        """
        if currency != 'usdt':
            price = str(self._r.get_usdt_price(currency + '_usdt'))
            return amount * Decimal(price)
        else:
            return amount

    @staticmethod
    def change_usdt_big_data(amount, currency: str, price_type: int = 1):
        """
        把币种转成USDT,价格来自 BIGdata数据库
        :param amount:
        :param currency:
        :param price_type: 1.现货  2.合约
        :return:
        """
        if currency != 'usdt':
            result = SuperexBigData.currency_new_price(
                symbol=f"{currency}_usdt",
                price_type=price_type,
                order_by='update_time desc',
                _is_print=False
            )
            if len(result) == 0:
                price = Decimal('0')
            else:
                price = result[0]['new_price']
            return amount * price
        else:
            return amount

    def change_btc_amount(self, amount, currency):
        """
        转BTC价格，使用REDIS
        :param amount:
        :param currency:
        :return:
        """
        if currency == 'btc':
            return amount
        else:
            if currency == 'usdt':
                return amount / Decimal(str(self._r.get_usdt_price('btc_usdt')))
            else:
                change_amount = amount * Decimal(str(self._r.get_usdt_price(currency + '_usdt')))
                return change_amount / Decimal(str(self._r.get_usdt_price('btc_usdt')))

    @staticmethod
    def change_btc_big_data(amount, currency, price_type: int = 1):
        """
        转BTC价格，使用BIGDATA.currency_new_price
        :param amount:
        :param currency:
        :param price_type: 1.现货  2.合约
        :return:
        """
        if currency == 'btc':
            return amount
        else:
            if currency == 'usdt':
                price = SuperexBigData.currency_new_price(
                    symbol="btc_usdt",
                    price_type=price_type,
                    order_by='update_time desc',
                    _is_print=False
                )[0]['new_price']
                return amount / price
            else:
                result = SuperexBigData.currency_new_price(
                    symbol=f"{currency}_usdt",
                    price_type=price_type,
                    order_by='update_time desc',
                    _is_print=False
                )
                if len(result) == 0:
                    change_price = Decimal('0')
                else:
                    change_price = result[0]['new_price']
                change_amount = amount * change_price
                price = SuperexBigData.currency_new_price(
                    symbol="btc_usdt",
                    price_type=price_type,
                    order_by='update_time desc',
                    _is_print=False
                )[0]['new_price']
                return change_amount / price

    @staticmethod
    def fee(transfer_amount: Decimal, currency_dict: dict) -> Decimal:
        """
        计算手续费
        :param transfer_amount: 转账金额
        :param currency_dict: 币的配置信息（currency_chain的查询数据结果）
        :return: 手续费收取金额
        """
        try:
            _type = currency_dict['fee_type']
            if _type == 1:
                return currency_dict['outflow_fee']
            elif _type == 2:
                return currency_dict['outflow_fee'] * transfer_amount
            elif _type == 3:
                a = currency_dict['outflow_fee']
                b = currency_dict['outflow_fee'] * transfer_amount
                if a > b:
                    return a
                else:
                    return b
            else:
                raise ValueError('手续费类型不存在')
        except KeyError:
            raise ValueError(f'currency_dict 为currency_chain的查询数据结果，当前数据为【{currency_dict}】')


def round_(number: (Decimal, float), _round: int, _type: int = 1):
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
    if number == Decimal('0'):
        return Decimal('0')
    if isinstance(number, Decimal) or isinstance(number, float):
        # 判断是否是科学计数法的数据
        if 'E' in str(number) or 'e' in str(number):
            # 转换为小数的形式
            number = float('{:f}'.format(number))
        if _type == 1:
            return Decimal(_format.format(number))
        elif _type == 2:
            if 'E' in str(number) or 'e' in str(number):
                # 转换为小数的形式
                number = str('{:f}'.format(number))
            temp = str(number).split('.')
            left = temp[0]
            try:
                # 可能为整数的情况
                right = temp[1]
            except IndexError:
                right = ''
            return Decimal(f"{left}.{right[:_round]}")
        elif _type == 3:
            temp = '0.'
            for _ in range(0, _round):
                temp += '0'
            temp += '9'

            temp = str(Decimal(abs(number)) + Decimal(temp)).split('.')
            left = temp[0]
            right = temp[1]
            return Decimal(f"{left}.{right[:_round]}")
        else:
            raise ValueError('_type: 1：四舍五入  2：截取   3：向上取整')
    else:
        raise ValueError(f'格式应该为Decimal或float，当前格式为{type(number)}')


if __name__ == '__main__':
    print(Calculate().change_free_spot_btc_amount(1, 64))
    # print(round_(Decimal('77'), 8, 2))
