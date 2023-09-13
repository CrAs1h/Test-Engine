# _*_ coding: utf-8 _*_
# Time:     2023/9/6 18:59
# Author:   Otter.Lin
# Describe:
import pymongo


class MongoDB:

    def __init__(self, collection_name):
        self._conn = pymongo.MongoClient('mongodb://root:TS_mongo245@192.168.10.245:27017')
        self._database = self._conn.get_database('superex_finance_test')
        self._collection = self._database.get_collection(collection_name)

    def get_one(self, **kwargs) -> dict:
        data = self._collection.find_one(kwargs)
        return data

    def get_many_data(self, **kwargs):
        """
           $lt ：小于
           $lte：小于等于
           $gt：大于
           $gte：大于等于
           $ne：不等于
           $in：在范围内
           $nin：不在范围内
           """
        pass

    def find(self, table, dic):
        '''
        :param table: str 数据库中的集合
        :param dic: dict 查询条件
        :return: list 返回查询到记录的列表
        '''
        collection = self.db[table]
        rep = list(collection.find(dic))

    def insert_one(self, dic):
        self._collection.insert_one(dic)


if __name__ == '__main__':
    m = MongoDB('flexibleProfitLog')
    a = m.get_one(userId=20220959, currency='usdt')
    print(a)
