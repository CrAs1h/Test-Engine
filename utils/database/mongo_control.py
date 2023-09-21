# _*_ coding: utf-8 _*_
# Time:     2023/9/6 18:59
# Author:   Otter.Lin
# Describe:
import pymongo


class MongoDB:

    def __init__(self, collection_name: str = 'flexibleProfitLog'):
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

    def insert_one(self, dic: dict):
        self._collection.insert_one(dic)

    def del_many(self, dic: dict):
        self._collection.delete_many(dic)


if __name__ == '__main__':
    m = MongoDB('flexibleProfitLog')
    a = m.del_many()
    print(a)
