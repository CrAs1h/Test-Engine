# _*_ coding: utf-8 _*_
# Time:     2023/9/21 14:11
# Author:   Otter.Lin
# Describe:
from utils.database.mysql_control import MysqlDB


class ModelOtc:
    def __init__(self):
        self._db = MysqlDB()

    def get_otc_order_detail(self, user_id):
        """
        :return:
        """
        sql = f"select * from `superex_otc`.otc_order_detail where user_id={user_id}"
        return self._db.query(sql)


if __name__ == '__main__':
    pass
