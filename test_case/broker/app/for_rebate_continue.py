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
        base_url = 'https://test-api.superex.bike'
        headers = {
            "language": 'en',
            'Content-Type': 'application/json',
            'Token': 'eyJ0eXAiOiJKV1QiLCJhbGciOiJIUzI1NiJ9.eyJ0b2tlbktleSI6InVzZXI6and0OnBjOjIwMjIwNzc3Iiwic2FsdCI6IjY1NmM4ZDQxODE1MDRiMmE4YWFhZjM4Ml8xOTIuMTY4LjEwLjYiLCJsb2dpblR5cGUiOiJwYyIsInNlc3Npb25JZCI6InNoaXJvOnNlc3Npb246cGM6MzM0ZjUzZTUtNjMxMi00ZDc0LWI4YTAtMzI1NjE5M2EyZDY4IiwidXNlck5hbWUiOiIxNTk3MTUxNzA5M0AxNjMuY29tIiwiZXhwIjoxNzAwMTkzNzA4LCJ1c2VySWQiOjIwMjIwNzc3fQ.pvbprdWIMwmeDadk-JT5Z_l90c_QC7BQrQvUqZqEkto'
        }
        sum = 0
        error_time = 0
        for _ in range(0, 20000):
            print("\n\n正在等待请求 >>>")
            sleep(0.2)
            print("开始请求 >>>")

            data = [
                {
                    'id': Context().get_random_order_no(),
                    'userId': 20221138,
                    'orderId': Context().get_random_order_no(),
                    'orderOppositeId': 0,
                    'symbol': '3518_usdt',
                    'tradeType': 2,
                    'tradeNumber': '0.000200000000',
                    'price': '886.88800000000',
                    'total': '5.61234000000000000000',
                    'totalCurrency': 'usdt',
                    'fee': '-1.00000000000000000000',
                    'feeCurrency': '3518',
                    'role': 1
                }
            ]
            result = post(url=base_url + '/broker/v3/public/spot-mq-order-test?count=1', data=dumps(data), headers=headers)
            sum += 1
            print(result.text)
            print(sum)


if __name__ == '__main__':
    t = ForRebateSpot()
    t.for_rebate()
