# _*_ coding: utf-8 _*_
# Time:     2023/9/14 15:05
# Author:   Otter.Lin
# Describe:
import bson

from utils.requests_tools.xxl_job_request import XXLJobRequest
from utils.database.mysql_control import MysqlDB
from utils.database.mongo_control import MongoDB
from utils.context_function.time import TimeUtils
from utils.user.user import get_user_ids
from utils.database.model.finance import ModelMongoFinance, ModelFinance
from utils.database.model.user_center import ModelUserCenter


class MoreUser:

    def __init__(self):
        self._md = MongoDB('flexibleProfitLog')
        self._db = MysqlDB()
        self._t = TimeUtils()
        self._mf = ModelFinance()
        self._mmf = ModelMongoFinance()
        self._user_center = ModelUserCenter()
        self.current_time = self._t.get_current_datetime('s')
        self.yesterday = self._t.calculate_later_datetime(days=-1)

    def insert_flexible_today_mongo_data(self):
        """
        活期当天的数据
        :return:
        """
        for item in self._user_center.filter_user_list(500):
            for _ in range(0, 10):
                # 时区问题要 -9
                self._mmf.insert_flexible_mongo_data(
                    item['id'], '3000', '0.0000026', '1', 0, self._t.calculate_datetime_dt(hours=-9)
                )

    def insert_account_transaction_data(self):
        issue_time = self.current_time[:-5] + "00:00"
        for _ in range(0, 10000):
            self._mf.insert_account_transaction(self.current_time, '20220959', 2, 100, 0.00026, 1, 999, 1, issue_time)

    def flexible_deposit(self):
        """
        添加活期申购记录
        :return:
        """
        sql = f"select * from superex_usercenter.user limit 100"
        for item in self._db.query(sql):
            self._mf.insert_deposit('2023-09-17 10:32:17', item['id'], 8, 0, 0,
                                    1, 1, 100, '2023-09-22 00:00:00',
                                    '2023-09-29 00:00:00', 0)

    def redemption_flexed_deposit(self):
        """
        插入赎回记录
        :return:
        """
        sql = f"select * from superex_usercenter.user limit 50"
        for item in self._db.query(sql):
            self._mf.insert_deposit('2023-09-17 10:32:17', item['id'], 8, 0, 0,
                                    1, 1, 100, '2023-09-22 00:00:00',
                                    '2023-09-29 00:00:00', 0)
            sql = f"select * from `superex_finance`.`deposit` where user_id={item['id']} order by id desc limit 1"

            deposit_id = self._db.query(sql, 'ONLY')['id']
            insert_sql = (f"INSERT INTO `superex_finance`.`deposit_redemption` (`id`,`create_time`, `update_time`,"
                          f" `user_id`, `product_id`, `deposit_id`, `type`, `state`, `day_limit`, `currency`,"
                          f" `amount`, `start_time`, `end_time`, `receive_time`, `purchase_time`) "
                          f"VALUES ({str('225586019254284' + str(deposit_id))},'2023-09-17 10:32:17',"
                          f" '2023-09-17 10:32:17',  {item['id']}, 8, {deposit_id},"
                          f" 1, 0, 7, 'usdt', 100.0000, '2023-09-22 00:00:00', '2023-09-29 00:00:00', "
                          f"NULL, '2023-09-21 10:31:48');")
            self._db.execute(insert_sql)


if __name__ == '__main__':
    t = MoreUser()
    # t.send()
    t.re_deposit()
