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


class MoreUser:

    def __init__(self):
        self._md = MongoDB('flexibleProfitLog')
        self._db = MysqlDB()
        self.current_time = TimeUtils().get_current_datetime('s')
        self.yesterday = TimeUtils().calculate_later_datetime(days=-1)

    def add_data(self):
        # 定期
        sql = (f"INSERT INTO `superex_finance`.`deposit` (`create_time`, `update_time`, `user_id`, `product_id`,"
               f" `deposit_purchase_id`, `type`, `day_limit`, `state`, `is_renew`, `currency`,"
               f" `amount`, `frozen`, `start_time`, `end_time`, `redemption_time`, `receive_time`, `is_pre_redemption`)"
               f" VALUES ('{self.yesterday}', '{self.yesterday}', {get_user_ids()[0]}, "
               f"10, 225586019254284288, 1, 365,"
               f" 1, 1, 'usdt', 1000.0000, 0.0000, '{self.current_time}', '2024-09-14 00:00:00', NULL, NULL, 1)")
        for _ in range(0, 1000):
            self._db.execute(sql)

    def add_fixed_data(self):
        """
        添加活期申购记录
        :return:
        """
        sql = f"select * from superex_usercenter.user limit 500"
        for item in self._db.query(sql):
            if item['id'] in (20220959, 20220113, 20220109, 20220964, 20220143):
                continue
            sql = (f"INSERT INTO `superex_finance`.`deposit` (`create_time`, `update_time`, `user_id`, `product_id`,"
                   f" `deposit_purchase_id`, `type`, `day_limit`, `state`, `is_renew`, `currency`,"
                   f" `amount`, `frozen`, `start_time`, `end_time`, `redemption_time`, `receive_time`, "
                   f"`is_pre_redemption`)"
                   f" VALUES ('{self.yesterday}', '{self.yesterday}', {item['id']}, "
                   f"1, 225586019254284288, 0, 0,"
                   f" 1, 1, 'usdt', 1000.0000, 0.0000, '{self.current_time}', '2024-09-14 00:00:00', NULL, NULL, 1)")
            self._db.execute(sql)

    def flexible_today_data(self):
        """
        活期当天的数据
        :return:
        """

        sql = f"select * from superex_usercenter.user limit 500"
        for item in self._db.query(sql):
            for i in range(0, 10):
                data = {
                    'userId': item['id'],
                    'currency': 'usdt',
                    'balance': bson.Decimal128('3000.0'),
                    'apr': bson.Decimal128('0.00000026'),
                    'profitBalance': bson.Decimal128('1.0'),
                    'state': 0,
                    'logTime': TimeUtils().calculate_datetime_dt(hours=-9)
                }
                self._md.insert_one(data)

    def test_data(self):
        for _ in range(0, 10000):
            sql = (
                f"INSERT INTO `superex_finance`.`account_transaction` (`create_time`, `update_time`, `user_id`,"
                f" `day_limit`, `currency`, `operation`, `deposit_amount`, `deposit_apr`, `amount`, `order_id`, "
                f"`product_id`, `issue_time`) VALUES ('2023-09-18 11:48:55', '2023-09-18 11:48:55', 20220959, 0,"
                f" 'usdt', 1, 500.00, 0.00000000, 123.00000000, 50, 12, '2023-09-18 11:48:55');")
            self._db.execute(sql)

    def send(self):
        self.add_data()
        self.add_fixed_data()
        self.flexible_today_data()
        input('完成数据录入，按任意键执行定时')
        XXLJobRequest().trigger('FinanceFixedProfitJobHandler')
        XXLJobRequest().trigger('FinanceFlexibleHourSendJobHandler')

    def add_f11ixed_data(self):
        """
        添加活期申购记录
        :return:
        """
        sql = f"select * from superex_usercenter.user limit 100"
        for item in self._db.query(sql):
            sql = (f"INSERT INTO `superex_finance`.`deposit` (`create_time`, `update_time`, `user_id`, `product_id`,"
                   f" `deposit_purchase_id`, `type`, `day_limit`, `state`, `is_renew`, `currency`,"
                   f" `amount`, `frozen`, `start_time`, `end_time`, `redemption_time`, `receive_time`, "
                   f"`is_pre_redemption`)"
                   f" VALUES ('2023-09-17 19:53:44', '2023-09-17 19:53:44', {item['id']}, "
                   f"8, 225586019254284228, 1, 1,"
                   f" 1, 1, 'usdt', 100.0000, 0.0000, '2023-09-18 00:00:00', '2023-09-21 00:00:00', NULL, NULL, 1)")
            self._db.execute(sql)

    def re_deposit(self):
        sql = f"select * from superex_usercenter.user limit 50"
        for item in self._db.query(sql):
            sql = (f"INSERT INTO `superex_finance`.`deposit` (`create_time`, `update_time`, `user_id`, `product_id`,"
                   f" `deposit_purchase_id`, `type`, `day_limit`, `state`, `is_renew`, `currency`,"
                   f" `amount`, `frozen`, `start_time`, `end_time`, `redemption_time`, `receive_time`, "
                   f"`is_pre_redemption`)"
                   f" VALUES ('2023-09-17 19:53:44', '2023-09-17 19:53:44', {item['id']}, "
                   f"8, 225586019254284228, 1, 1,"
                   f" 1, 1, 'usdt', 100.0000, 0.0000, '2023-09-18 00:00:00', '2023-09-21 00:00:00', NULL, NULL, 1)")
            self._db.execute(sql)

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
