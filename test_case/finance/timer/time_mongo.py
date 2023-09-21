# _*_ coding: utf-8 _*_
# Time:     2023/9/14 10:40
# Author:   Otter.Lin
# Describe:
import bson
from random import randint

from utils.database.mongo_control import MongoDB
from utils.context_function.time import TimeUtils
from utils.user.user import get_user_ids


class TestMongoData:

    def __init__(self):
        self.md = MongoDB("flexibleProfitLog")

    def del_data(self):
        #  删除该用户的所有数据
        self.md.del_many({'userId': 20220958})
        self.md.del_many({'userId': 20220959})

    def flexible_data(self):
        for user_id in [20220959, 20220958]:
            balance = 3000
            profit = 1
            for i in range(1, 5):
                if i % 2 == 0:
                    balance = 6000
                    profit = 2
                data = {
                    'userId': user_id,
                    'currency': 'usdt',
                    'balance': bson.Decimal128(str(balance)),
                    'apr': bson.Decimal128('0.00000026'),
                    'profitBalance': bson.Decimal128(str(profit)),
                    'state': 0,
                    'logTime': TimeUtils().calculate_datetime_dt(days=randint(-5, 0), hours=randint(-12, 12))
                }
                self.md.insert_one(data)

    def flexible_data_one(self):
        for _ in range(0, 100):
            for uid in get_user_ids():
                data = {
                    'userId': uid,
                    'currency': 'usdt',
                    'balance': bson.Decimal128(str(3000)),
                    'apr': bson.Decimal128('0.00000026'),
                    'profitBalance': bson.Decimal128(str(0.01)),
                    'state': 0,
                    'logTime': TimeUtils().calculate_datetime_dt(hours=-9)
                }
                self.md.insert_one(data)

    def flexible_today_data(self):
        """
        活期当天的数据
        :return:
        """
        for i in range(1, 10):
            data = {
                'userId': 20220959,
                'currency': 'usdt',
                'balance': bson.Decimal128('3000.0'),
                'apr': bson.Decimal128('0.00000026'),
                'profitBalance': bson.Decimal128('1.0'),
                'state': 0,
                'logTime': TimeUtils().calculate_datetime_dt(hours=-1)
            }
            self.md.insert_one(data)
    def te11st(self):
        data = {
            'userId': 20220959,
            'currency': 'usdt',
            'balance': bson.Decimal128(str(100)),
            'apr': bson.Decimal128('0.00000026'),
            'profitBalance': bson.Decimal128(str(1)),
            'state': 0,
            'logTime': TimeUtils().calculate_datetime_dt(days=randint(-3, 0), hours=randint(-12, 12))
        }
        self.md.insert_one(data)

if __name__ == '__main__':
    t = TestMongoData()
    t.del_data()


59    23.02
13    23.02

964      21 48
959      21 48



