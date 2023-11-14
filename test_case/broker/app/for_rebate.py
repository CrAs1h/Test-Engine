# _*_ coding: utf-8 _*_
# Time:     2023/11/14 10:37
# Author:   Otter.Lin
# Describe:
from requests import post
from json import dumps


class ForRebate:
    def for_rebate(self):
        data = [{'id': 334412857223544833, 'userId': 20221138, 'orderId': 334412857093390336, 'orderOppositeId': 0,
                 'symbol': 'rats-brc20_usdt', 'tradeType': 2, 'tradeNumber': '0.000200000000',
                 'price': '28359.300000000000',
                 'total': '5.67186000000000000000', 'totalCurrency': 'usdt', 'fee': '-1.00000000000000000000',
                 'feeCurrency': 'rats-brc20', 'role': 1},
                {'id': 334412857223544835, 'userId': 20221138, 'orderId': 334412857093390336, 'orderOppositeId': 0,
                 'symbol': 'rats-brc20_usdt', 'tradeType': 2, 'tradeNumber': '0.000600000000',
                 'price': '28359.200000000000',
                 'total': '17.01552000000000000000', 'totalCurrency': 'usdt', 'fee': '-1.00000000000000000000',
                 'feeCurrency': 'rats-brc20', 'role': 1},
                {'id': 334412857236127745, 'userId': 20221138, 'orderId': 334412857093390336, 'orderOppositeId': 0,
                 'symbol': 'rats-brc20_usdt', 'tradeType': 2, 'tradeNumber': '0.000500000000',
                 'price': '28359.100000000000',
                 'total': '14.17955000000000000000', 'totalCurrency': 'et', 'fee': '-1.00000000000000000000',
                 'feeCurrency': 'rats-brc20', 'role': 1},
                {'id': 334412857244516353, 'userId': 20221138, 'orderId': 334412857093390336, 'orderOppositeId': 0,
                 'symbol': 'rats-brc20_usdt', 'tradeType': 2, 'tradeNumber': '0.000300000000',
                 'price': '28358.700000000000',
                 'total': '8.50761000000000000000', 'totalCurrency': 'et', 'fee': '-1.00000000000000000000',
                 'feeCurrency': 'et', 'role': 1},
                {'id': 334412857248710657, 'userId': 20221138, 'orderId': 334412857093390336, 'orderOppositeId': 0,
                 'symbol': 'rats-brc20_usdt', 'tradeType': 2, 'tradeNumber': '0.000400000000',
                 'price': '28358.500000000000',
                 'total': '11.34340000000000000000', 'totalCurrency': 'et', 'fee': '-1.00000000000000000000',
                 'feeCurrency': 'et', 'role': 1},
                {'id': 334412857248710658, 'userId': 20221138, 'orderId': 334412857093390336, 'orderOppositeId': 0,
                 'symbol': 'rats-brc20_usdt', 'tradeType': 2, 'tradeNumber': '0.000400000000',
                 'price': '28358.500000000000',
                 'total': '11.34340000000000000000', 'totalCurrency': 'et', 'fee': '-1.00000000000000000000',
                 'feeCurrency': 'et', 'role': 1}
                ]

        base_url = 'http://192.168.10.215:51035'
        headers = {'Content-Type': 'application/json'}

        for _ in range(0, 1000):
            result = post(url=base_url + '/v3/public/spot-mq-order-test', data=dumps(data), headers=headers)
            print(result.text)


if __name__ == '__main__':
    t = ForRebate()
    t.for_rebate()
