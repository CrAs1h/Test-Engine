# _*_ coding: utf-8 _*_
# Time:     2023/9/21 14:11
# Author:   Otter.Lin
# Describe:
from bson import Decimal128
from datetime import datetime

from utils.database.mysql_control import MysqlDB
from utils.database.mongo_control import MongoDB
from utils.context_function.time import TimeUtils


class ModelFinance:
    def __init__(self):
        self._db = MysqlDB()
        self._t = TimeUtils()
        self.current_time = self._t.get_current_datetime('s')
        self.yesterday = self._t.calculate_later_datetime(days=-1)

    def insert_account_transaction(self, create_time: str, user_id: str, operation: int, deposit_amount: float,
                                   deposit_apr: float, amount: float, order_id: int, product_id: int, issue_time: str
                                   ):
        """
        :param create_time:
        :param user_id:
        :param operation: 0：转入，1：转出，2：活期收益，3:定期收益，4：支出 ；5:定期申购成功 6:定期赎回本金 7:活期申购成功 8:活期赎回本金
        :param deposit_amount:
        :param deposit_apr:
        :param amount:
        :param order_id:
        :param product_id:
        :param issue_time:
        :return:
        """
        sql = (
            f"INSERT INTO `superex_finance`.`account_transaction` (`create_time`, `update_time`, `user_id`,"
            f" `day_limit`, `currency`, `operation`, `deposit_amount`, `deposit_apr`, `amount`, `order_id`, "
            f"`product_id`, `issue_time`) VALUES ({create_time}, {create_time}, {user_id}, 0, 'usdt', "
            f"{operation}, {deposit_amount},{deposit_apr}, {amount}, {order_id}, {product_id}, {issue_time})")
        self._db.execute(sql)

    def insert_deposit(self, create_time: str, user_id: str, product_id: int, deposit_type: int, day_limit: int,
                       state: int, is_renew: int, amount: float, start_time: str, end_time: str,
                       is_pre_redemption: int):
        """
        插入存款
        :param create_time:
        :param user_id:
        :param product_id:
        :param deposit_type:
        :param day_limit:
        :param state:
        :param is_renew:
        :param amount:
        :param start_time:
        :param end_time:
        :param is_pre_redemption:
        :return:
        """
        sql = (f"INSERT INTO `superex_finance`.`deposit` (`create_time`, `update_time`, `user_id`, `product_id`,"
               f" `deposit_purchase_id`, `type`, `day_limit`, `state`, `is_renew`, `currency`,"
               f" `amount`, `frozen`, `start_time`, `end_time`, `redemption_time`, `receive_time`, "
               f"`is_pre_redemption`)"
               f" VALUES ({create_time}, {create_time}, {user_id}, {product_id}, 200000000000000000, "
               f"{deposit_type}, {day_limit}, {state}, {is_renew}, 'usdt', {amount}, 0.0000, {start_time},"
               f" {end_time}, NULL, NULL, {is_pre_redemption})")
        self._db.execute(sql)

    def insert_deposit_redemption(self, _id: int, create_time: str, user_id: int, product_id, deposit_id: int,
                                  deposit_type: int, state: int, day_limit: int, amount, start_time, end_time,
                                  purchase_time):
        """
        插入存款赎回数据
        :param _id:
        :param create_time:
        :param user_id:
        :param product_id:
        :param deposit_id:
        :param deposit_type:
        :param state:
        :param day_limit:
        :param amount:
        :param start_time:
        :param end_time:
        :param purchase_time:
        :return:
        """
        insert_sql = (f"INSERT INTO `superex_finance`.`deposit_redemption` (`id`,`create_time`, `update_time`,"
                      f" `user_id`, `product_id`, `deposit_id`, `type`, `state`, `day_limit`, `currency`,"
                      f" `amount`, `start_time`, `end_time`, `receive_time`, `purchase_time`) "
                      f"VALUES ({_id},{create_time},{create_time},{user_id}, {product_id}, {deposit_id},"
                      f"{deposit_type},{state},{day_limit}, 'usdt', {amount}, {start_time},{end_time},"
                      f" NULL, {purchase_time})")
        self._db.execute(insert_sql)

    def delete_product(self, product_id: int):
        """
        清理相关测试数据
        :param product_id:
        :return:
        """
        sql = f"delete from superex_finance.deposit where product_id={product_id}"
        self._db.execute(sql)
        sql = f"delete from superex_finance.deposit_purchase where product_id={product_id}"
        self._db.execute(sql)
        sql = f"delete from superex_finance.deposit_redemption where product_id={product_id}"
        self._db.execute(sql)
        sql = f"delete from superex_finance.product where id={product_id}"
        self._db.execute(sql)
        sql = f"delete from superex_finance.product_apr where product_id={product_id}"
        self._db.execute(sql)
        sql = f"delete from superex_finance.product_quota where product_id={product_id}"
        self._db.execute(sql)
        sql = f"delete from superex_finance.platform_user_profit where product_id={product_id}"
        self._db.execute(sql)
        sql = f"delete from superex_finance.account_transaction where product_id={product_id}"
        self._db.execute(sql)

    def get_award_apr(self):
        return self._db.query('select * from superex_finance.apr_trend ORDER BY id desc LIMIT 1 ', 'only')


class ModelMongoFinance:

    def __init__(self):
        self._md = MongoDB('superex_finance', 'flexibleProfitLog')
        self._t = TimeUtils()

    def insert_flexible_mongo_data(self, user_id: int, balance: str, apr: str, profit: str, state: int,
                                   log_time: datetime):
        """
        添加活期 Mongo 每分钟数据 （注意时区问题，要 -8）
        :param user_id:
        :param balance:
        :param apr:
        :param profit:
        :param state:
        :param log_time:
        :return:
        """
        data = {
            'userId': user_id,
            'currency': 'usdt',
            'balance': Decimal128(balance),
            'apr': Decimal128(apr),
            'profitBalance': Decimal128(profit),
            'state': state,
            'logTime': log_time
        }
        self._md.insert_one(data)

    def del_many_user(self, user_id):
        self._md.del_many({'userId': user_id})


if __name__ == '__main__':
    t = ModelFinance()
    mm = ModelMongoFinance()
    mm.del_many_user(20220619)
