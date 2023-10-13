# _*_ coding: utf-8 _*_
# Time:     2023/9/21 14:11
# Author:   Otter.Lin
# Describe:
from utils.database.mysql_control import MysqlDB


class ModelTrade:
    def __init__(self):
        self._db = MysqlDB()

    def get_spot_order_record(self, user_id, order_id):
        """
        获取现货交易数据
        :param user_id:
        :param order_id:
        :return:
        """
        sql = f"select * from `superex_trade`.spot_order_record where user_id = {user_id} and order_id = {order_id}"
        return self._db.query(sql)


if __name__ == '__main__':
    t = ModelTrade()
    t.get_spot_order_record('20220997', '332188213397422080')
