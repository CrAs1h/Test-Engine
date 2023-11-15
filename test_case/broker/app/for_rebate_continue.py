# _*_ coding: utf-8 _*_
# Time:     2023/11/14 10:37
# Author:   Otter.Lin
# Describe:
from requests import post
from json import dumps
from time import sleep
from utils.context_function.context import Context


class ForRebateSpot:
    @staticmethod
    def for_rebate():
        base_url = 'http://192.168.10.215:51035'
        headers = {
            'Content-Type': 'application/json'
        }
        sum = 0
        error_time = 0
        for _ in range(0, 1000000):
            print("\n\n正在等待请求 >>>")
            sleep(0.5)
            print("开始请求 >>>")

            data = [
                {
                    'id': Context().get_random_order_no(),
                    'userId': 20221138,
                    'orderId': Context().get_random_order_no(),
                    'orderOppositeId': 0,
                    'symbol': 'rats-brc20_usdt',
                    'tradeType': 2,
                    'tradeNumber': '0.000200000000',
                    'price': '886.88800000000',
                    'total': '5.61234000000000000000',
                    'totalCurrency': 'usdt',
                    'fee': '-1.00000000000000000000',
                    'feeCurrency': 'rats-brc20', 'role': 1
                }
            ]
            result = post(url=base_url + '/v3/public/spot-mq-order-test', data=dumps(data), headers=headers)
            sum += 1
            print(result.text)
            print(sum)


if __name__ == '__main__':
    t = ForRebateSpot()
    t.for_rebate()
