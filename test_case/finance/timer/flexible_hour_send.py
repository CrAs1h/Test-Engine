# _*_ coding: utf-8 _*_
# Time:     2023/9/14 15:05
# Author:   Otter.Lin
# Describe:

from unittest import TestCase, main

from utils.context_function.time import TimeUtils
from utils.database.mongo_control import MongoDB
from utils.requests_tools.xxl_job_request import XXLJobRequest
from utils.database.mysql_control import MysqlDB
from test_case.finance.timer.assert_account import FinanceAccount
from utils.context_function.time import TimeUtils
from utils.user.user import get_user_ids, get_user_list


class TestFlexibleHourSend(TestCase):

    @classmethod
    def setUpClass(cls) -> None:
        cls._db = MysqlDB()
    def setUp(self) -> None:
        # pass
        # FinanceAccount().reset_user_account(0)
        self.current_time = TimeUtils().get_current_datetime('s')
        print(get_user_ids()[0])

    def test_step1_add_deposit(self):
        """
        FinanceFixedProfitJobHandler
        :return:
        """
        # 重置系统账户
        FinanceAccount().reset_user_account(0)
        sql = (f"INSERT INTO `superex_finance`.`deposit` (`create_time`, `update_time`, `user_id`, `product_id`,"
               f" `deposit_purchase_id`, `type`, `day_limit`, `state`, `is_renew`, `currency`,"
               f" `amount`, `frozen`, `start_time`, `end_time`, `redemption_time`, `receive_time`, `is_pre_redemption`)"
               f" VALUES ('{self.current_time}', '{self.current_time}', {get_user_ids()[0]}, "
               f"6, 225586019254284288, 1, 365,"
               f" 1, 1, 'usdt', 500.0000, 0.0000, '2023-09-15 00:00:00', '2024-09-14 00:00:00', NULL, NULL, 1)")

        # 执行插入测试数据
        self._db.execute(sql)
        # 执行定时任务
        XXLJobRequest().trigger('FinanceFixedProfitJobHandler')

if __name__ == '__main__':
    main()
