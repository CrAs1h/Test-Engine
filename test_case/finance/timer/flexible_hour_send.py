# _*_ coding: utf-8 _*_
# Time:     2023/9/14 15:05
# Author:   Otter.Lin
# Describe:

from utils.context_function.time import TimeUtils
from utils.database.mongo_control import MongoDB
from utils.requests_tools.xxl_job_request import XXLJobRequest
from utils.database.mysql_control import MysqlDB
from test_case.finance.timer.assert_account import FinanceAccount
from utils.context_function.time import TimeUtils
from utils.user.user import get_user_ids, get_user_list


class MoreUser:

    def __init__(self):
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
        for _ in range(0, 500):
            self._db.execute(sql)

    def add_fixed_data(self):
        sql = f"select * from superex_usercenter.user limit 5"

        for item in self._db.execute(sql):
            print(item['id'])
        return
        sql = (f"INSERT INTO `superex_finance`.`deposit` (`create_time`, `update_time`, `user_id`, `product_id`,"
               f" `deposit_purchase_id`, `type`, `day_limit`, `state`, `is_renew`, `currency`,"
               f" `amount`, `frozen`, `start_time`, `end_time`, `redemption_time`, `receive_time`, `is_pre_redemption`)"
               f" VALUES ('{self.yesterday}', '{self.yesterday}', {uid}, "
               f"1, 225586019254284288, 0, 0,"
               f" 1, 1, 'usdt', 1000.0000, 0.0000, '{self.current_time}', '2024-09-14 00:00:00', NULL, NULL, 1)")
        self._db.execute(sql)

    def send(self):
        self.add_fixed_data()
        return
        t = input('完成数据录入，按任意键执行定时')
        XXLJobRequest().trigger('FinanceFixedProfitJobHandler')
        XXLJobRequest().trigger('FinanceFlexibleHourSendJobHandler')


if __name__ == '__main__':
    t = MoreUser()
    t.send()
