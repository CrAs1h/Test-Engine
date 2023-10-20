# _*_ coding: utf-8 _*_
# Time:     2023/10/11 16:16
# Author:   Otter.Lin
# Describe:
from decimal import Decimal
from utils.database.mysql_control import MysqlDB

import allure
import pytest

from utils.logging.log_decorator import INFO


@allure.epic("代理商")
@allure.feature("数据迁移")
@allure.severity("blocker")
class TestUserInvitation:
    db = MysqlDB()

    @classmethod
    def setup_class(cls):
        pass

    def setup_method(self):
        pass

    def get_old_invitation(self):
        sql = "select * from `superex_trade`.user_invitation"
        self.db.query(sql)

    @allure.story("邀请码迁移")
    def test_data(self):
        """
        # TODO 没有写断言，只是测试工具
        :return:
        """
        data_list = self.mb.get_user_assets(user_id=1001, trade_type=1)
        self.calculator(data_list)
