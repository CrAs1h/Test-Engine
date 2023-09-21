# _*_ coding: utf-8 _*_
# Time:     2023/9/14 10:40
# Author:   Otter.Lin
# Describe:
import bson
from random import randint

from utils.database.mongo_control import MongoDB
from utils.context_function.time import TimeUtils
from utils.user.user import get_user_ids
from utils.database.model.finance import ModelMongoFinance


class TestMongoData:

    def __init__(self):
        self._mmf = ModelMongoFinance()
        self._t = TimeUtils()

    def del_data(self):
        #  删除该用户的所有数据
        self._mmf.del_many_user(20220958)
        self._mmf.del_many_user(20220959)

    def flexible_data(self, user_list: list):
        """
        添加为特定用户添加活期 每分钟数据
        :return:
        """
        for user_id in user_list:
            balance = 3000
            profit = 1
            for i in range(1, 5):
                if i % 2 == 0:
                    balance = 6000
                    profit = 2
                self._mmf.insert_flexible_mongo_data(user_id, str(balance), '0.00000026', str(profit), 0,
                                                     self._t.calculate_datetime_dt(hours=randint(-72, 0)))


if __name__ == '__main__':
    t = TestMongoData()
    t.flexible_data([20220959, 20220958])
