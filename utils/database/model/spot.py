# _*_ coding: utf-8 _*_
# Time:     2023/9/21 14:11
# Author:   Otter.Lin
# Describe:
from utils.database.mysql_control import MysqlDB


class ModelSpot:
    def __init__(self):
        self._db = MysqlDB()

    def get_spot_user_assets(self, user_id, currency=None):
        """
        :param user_id:
        :param currency:
        :return:
        """
        if currency:
            sql = f"select * from `superex_trade`.spot_user_assets where user_id = {user_id} and '{currency}'"
        else:
            sql = f"select * from superex_trade.spot_user_assets where user_id = {user_id} "

        return self._db.query(sql)

    def assert_spot_user_assets(self, user_id, currency, available, frozen):
        """
        :param user_id:
        :param currency:
        :param available:
        :param frozen:
        :return:
        """
        sql = (f"select * from `superex_trade`.spot_user_assets where user_id = {user_id} and currency='{currency}' "
               f"and available={available} and frozen = {frozen}")
        result = self._db.query(sql)
        if len(result) == 1:
            return True
        else:
            return False
