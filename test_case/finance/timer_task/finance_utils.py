# _*_ coding: utf-8 _*_
# Time:     2023/9/14 18:58
# Author:   Otter.Lin
# Describe:

from utils.database.mysql_control import MysqlDB
from utils.user.user import get_user_list, get_user_ids


class FinanceAccount:
    def __init__(self):
        self._db = MysqlDB()
        self.user_list = get_user_list()
        self.user_ids = get_user_ids()

    def reset_platform_account(self, amount):
        """
        重置平台账户 0-4 账户的金额
        :param amount:
        :return:
        """
        for i in range(0, 5):
            sql = (f'update superex_finance.platform_account set balance = {amount} '
                   f'where operation={i}')
            self._db.execute(sql)

    def reset_user_account(self, balance=0):
        """
        重置 测试账户用户资产
        :return:
        """
        # 重置账户资产
        sql = f"update superex_finance.account set balance={balance} where user_id in {tuple(self.user_ids)}"
        self._db.execute(sql)
        # 删除账户交易记录
        sql = f"delete from superex_finance.account_transaction where user_id in {tuple(self.user_ids)}"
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
    a = f.reset_user_account(100)
    print(a)
