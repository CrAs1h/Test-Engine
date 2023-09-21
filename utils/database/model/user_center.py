# _*_ coding: utf-8 _*_
# Time:     2023/9/21 14:29
# Author:   Otter.Lin
# Describe:
from utils.database.mysql_control import MysqlDB


class ModelUserCenter:
    def __init__(self):
        self._db = MysqlDB()

    def filter_user_list(self, limit: int) -> list:
        """
        获取用户
        :param limit:
        :return:
        """
        sql = f"select * from superex_usercenter.user limit {limit}"
        result = self._db.query(sql)
        return result
