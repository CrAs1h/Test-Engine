# _*_ coding: utf-8 _*_
# Time:     2023/9/6 18:59
# Author:   Otter.Lin
# Describe:

import pymongo

from utils import config

"""
使用方法见 MongoDB.md
https://www.php.cn/faq/550996.html
"""


class MongoDB:

    def __init__(self, database: str, collection_name: str):
        hosts = ''
        for host in config.mongo_db.host:
            hosts += host + ','
        hosts = hosts[:-1]
        url = f'{config.mongo_db.username}:{config.mongo_db.password}@{hosts}'
        self._conn = pymongo.MongoClient('mongodb://' + url)
        # 选择数据库以及集合
        self._database = self._conn.get_database(database)
        self._collection = self._database.get_collection(collection_name)

    def find_one(self, condition: dict) -> dict:
        """
        查询最新结果
        :param condition:
        :return:
        """
        data = self._collection.find_one(condition)
        return data

    def find(self, condition: dict) -> list:
        """
        查询多个结果
        :param condition: {'age': {'$gt': 12}}, {'stu_name': 1, 'class_name': 1, 'age': 1}
        :return:
        """
        data = [temp for temp in self._collection.find(condition)]
        return data

    def aggregate(self, condition: list):
        data = [temp for temp in self._collection.aggregate(condition)]
        return data

    def find_and_sort(self, find_condition: dict, sort_condition: [tuple, list]) -> list:
        """
        查询后再排序
        :param find_condition: {'age': {'$gt': 12}}, {'stu_name': 1, 'class_name': 1, 'age': 1}
        :param sort_condition: sort([('age', DESCENDING),("grade.score", DESCENDING),]
        :return:
        """
        # ACS:1   DESC: -1
        # sort("grade.score", DESCENDING)
        # sort([('age', DESCENDING),("grade.score", DESCENDING),]
        if type(sort_condition) == tuple:
            data = [temp for temp in self._collection.find(find_condition).sort(*sort_condition)]
            return data
        elif type(sort_condition) == list:
            data = [temp for temp in self._collection.find(find_condition).sort(sort_condition)]
            return data
        else:
            raise TypeError("sort_condition 应该是元组或者列表")

    def insert_one(self, dic: dict):
        """
        插入文档，请使用MongoDb支持的数据类型
        :param dic:
        :return:
        """
        self._collection.insert_one(dic)

    def del_many(self, dic: dict):
        """
        删除文档
        :param dic:
        :return:
        """
        self._collection.delete_many(dic)

    def update_one(self, filter_data: dict, update: dict):
        """
        修改Mongo数据
        :param filter_data: 筛选条件
        :param update:
        :return:
        """
        self._collection.update_one(
            filter_data,
            {'$set': update}
        )


if __name__ == '__main__':
    mg = MongoDB('superex_kline','free_spot_k_29')

    # mongo_db = MongoDB('superex', 'user_currency_avg')
    # # mongo_db.del_many({'_id': '569901382_-tap'})
    #
    # for _ in range(0, 10):
    #     user_id = str(random.randint(999999, 1000000000))
    #     coin_list = ['-tap', 'dmt-nat', 'atomarc20', 'btc']
    #     coin = choice(coin_list)
    #     data = {
    #         '_id': str(user_id + '_' + coin),
    #         'user_id': Decimal128(user_id),
    #         'currency': coin,
    #         'amount': Decimal128(str(uniform(0, 20000))),
    #         'avg_usdt': Decimal128(str(uniform(0, 20000)))
    #     }
    #     mongo_db.insert_one(data)
    #     t = data
    #     t['currency'] = 'test'
    #     print(data)
    #     mongo_db.del_many({'_id':data['_id']})
