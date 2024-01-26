# _*_ coding: utf-8 _*_
# Time:     2023/9/6 18:59
# Author:   Otter.Lin
# Describe:
import pymongo

from utils import config
from pymongo import ASCENDING, DESCENDING

"""
使用方法见 MongoDB.md
https://www.php.cn/faq/550996.html
"""


class MongoDB:

    def __init__(self, database: str, collection_name: str):
        user, password, port = self._get_connect(config.mongo_db.host)
        url = f'{user}:{password}@{config.mongo_db.host}:{port}'
        self._conn = pymongo.MongoClient('mongodb://' + url)
        # 选择数据库以及集合
        self._database = self._conn.get_database(database)
        self._collection = self._database.get_collection(collection_name)

    @staticmethod
    def _get_connect(host):
        if host == '192.168.10.245':
            return 'root', 'TS_mongo245', 27017
        elif host == '192.168.10.243':
            return 'mongodb', 'TS_mongod888', 27017
        else:
            raise ValueError('请配置连接信息')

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


if __name__ == '__main__':
    mongo_db = MongoDB('superex', 'assets_statistics_day')
    a = mongo_db.find_and_sort({"userId": 20220984}, [('window_start', ASCENDING)])
    print(a)
    from datetime import datetime

    a = mongo_db.find(
        {"userId": 20220113, "window_start": datetime.strptime('2023-09-14 16:00:00', '%Y-%m-%d %H:%M:%S')})
    print(a)
