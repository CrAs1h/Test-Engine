# _*_ coding: utf-8 _*_
# Time:     2023/9/21 18:21
# Author:   Otter.Lin
# Describe:
from utils.database.mysql_control import MysqlDB
from utils.database.mongo_control import MongoDB
from utils.context_function.time import TimeUtils
from utils.user.user import get_user_ids


class InitProject:

    def __init__(self):
        self._db = MysqlDB()
        self._md = MongoDB()
        self.user_list_tuple = tuple(get_user_ids())
        self.user_list = get_user_ids()

    def init_user_account(self, amount: float = 1000):
        """
        初始化资金
        :param amount:初始化资金
        :return:
        """
        sql = (
            f"UPDATE `superex_finance`.account set balance={amount},flexible_balance={amount},frozen_balance={amount} "
            f"where user_id in {self.user_list_tuple}")
        self._db.execute(sql)

    def init_assets_account(self, available: float = 1000):
        """
        初始化 现货 账户
        :param available:
        :return:
        """
        sql = (f"update `superex_trade`.spot_user_assets set available={available} "
               f"where currency='usdt' and user_id in {self.user_list_tuple}")
        self._db.execute(sql)

    def init_platform_account(self, amount: float = 0):
        sql = (
            f"UPDATE `superex_finance`.account set balance={amount},flexible_balance={amount},frozen_balance={amount} "
            f"where user_id in {self.user_list_tuple}")
        self._db.execute(sql)


if __name__ == '__main__':
    i = InitProject()
    i.init_user_account(100)
