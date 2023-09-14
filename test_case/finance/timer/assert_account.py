# _*_ coding: utf-8 _*_
# Time:     2023/9/14 18:58
# Author:   Otter.Lin
# Describe:
from utils.database.mysql_control import MysqlDB


class FinanceAccount:
    def __init__(self):
        self._db = MysqlDB()

    def reset_platform_account(self, amount):
        """
        重置 0-4 账户的金额
        :param amount:
        :return:
        """
        for i in range(0, 5):
            sql = (f'update superex_finance.platform_account set balance = {amount} '
                   f'where operation={i}')
            self._db.execute(sql)

    def get_platform_account(self, operation):
        sql = f"select * from superex_finance.platform_account where operation = {operation} and currency='usdt'"
        return self._db.query(sql, 'only')

    def get_user_account(self, user_id):
        sql = f"select * from superex_finance.account where user_id = {user_id} and currency='usdt'"
        return self._db.query(sql, 'only')

    def get_assets_account(self, user_id):
        sql = f"select * from superex_trade.spot_user_assets where user_id = {user_id} and currency='usdt'"
        return self._db.query(sql, 'only')


if __name__ == '__main__':
    f = FinanceAccount()
    a = f.reset_platform_account(2000)
    print(a)
