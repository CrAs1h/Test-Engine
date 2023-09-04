# _*_ coding: utf-8 _*_
# Time:     2023/9/3 15:25
# Author:   Otter.Lin
# Describe:
from time import sleep
from decimal import *

from utils.logging.log_decorator import INFO

import pytest
from unittest import TestCase, main, skip


class T(TestCase):
    """
    PYTHON脚本数据用【绿色INFO】
    开发数据库执行数据用【黄色WARING】输出
    断言左侧为【开发数据】，右侧为【脚本计算数据】
    """

    @classmethod
    def setUpClass(cls):
        from utils.database.mysql_control import MysqlDB
        from utils.database.redis_control import RedisHandler
        from utils.context_function.time import TimeUtils
        from utils.unit_test.income import Income
        # 小数位数

        cls.db = MysqlDB()
        cls.redis = RedisHandler()
        cls.current_min_start = TimeUtils().get_current_datetime('m') + ':00'
        cls.current_min_end = TimeUtils().get_current_datetime('m') + ':59'

        # cls.current_min_start = '2023-09-03 15:56:00'
        # cls.current_min_end = '2023-09-03 15:56:59'

        cls.current_hours_start = TimeUtils().get_current_datetime('h') + ':00:00'
        cls.current_hours_end = TimeUtils().get_current_datetime('h') + ':59:59'
        cls.current_day_start = TimeUtils().get_current_datetime('D') + ' 00:00:00'
        cls.current_day_end = TimeUtils().get_current_datetime('D') + ' 23:59:59'

        income = Income().income_calculator()
        cls.min_base_year_apr = income[0]
        cls.min_award_year_apr = income[1]
        cls.min_sum_year_apr = income[0] + income[1]
        # 平台本金账户【0】
        cls.platform_capital_account = None
        # 利息垫付账户【1】
        cls.platform_interest_account = None
        # 平台理财本金账户【2】
        cls.platform_property_capital_account = None
        # 平台理财利息账户【3】
        cls.platform_property_interest_account = None
        # 公司息差收入账户【4】
        cls.platform_interest_difference_account = None
        # 操作前用户资产
        cls.before_account_list = None

    def setUp(self) -> None:
        """
        执行每一段测试用例实时获取平台账户资产信息
        :return:
        """
        T.platform_capital_account = self.db.query('select * from superex_finance.platform_account '
                                                   'where operation = 0 and currency="usdt"', 'only')['balance']
        T.platform_interest_account = self.db.query('select * from superex_finance.platform_account '
                                                    'where operation = 1 and currency="usdt"', 'only')['balance']
        T.platform_property_capital_account = self.db.query('select * from superex_finance.platform_account '
                                                            'where operation = 2 and currency="usdt"',
                                                            'only')['balance']
        T.platform_property_interest_account = self.db.query(
            'select * from superex_finance.platform_account where operation = 3 and currency="usdt"',
            'only')['balance']
        T.platform_interest_difference_account = self.db.query(
            'select * from superex_finance.platform_account where operation = 4 and currency="usdt"',
            'only')['balance']

        INFO.logger.info('平台本金账户:' + str(self.platform_capital_account))
        INFO.logger.info('利息垫付账户:' + str(self.platform_interest_account))
        INFO.logger.info('平台理财本金账户:' + str(self.platform_property_capital_account))
        INFO.logger.info('平台理财利息账户:' + str(self.platform_property_interest_account))
        INFO.logger.info('公司息差收入账户:' + str(self.platform_interest_difference_account))

        # 用户资产列表
        t = dict()
        user_account_list = self.db.query('select * from superex_finance.account where currency="usdt"')
        for user_account in user_account_list:
            t[str(user_account['user_id'])] = user_account
        T.before_account_list = t

    @skip
    def test_admin_loan_delay(self):
        """
        后台-延期付息  0点00分10秒执行
        LoanStateDelayJobHandler
        :return:
        """
        pass

    @skip
    def test_admin_loan_pay_interest(self):
        """
        后台-应付利息	00点0分15秒执行
        LoanArInterestJobHandler
        :return:
        """
        pass

    @skip
    def test_admin_interest_flat(self):
        """
        后台-平台利息配平 23点59分50秒执行
        InterestFlatJobHandler
        :return:
        """
        pass

    @skip
    def test_admin_principal_flat(self):
        """
        后台-平台本金配平 23点59分50秒执行
        PrincipalFlatJobHandler
        :return:
        """
        pass

    @skip
    def test_admin_call_capital(self):
        """
        后台-资金使用情况统计 00点05分00秒执行
        CallCapitalJobHandler
        :return:
        """
        pass

    @skip
    def test_admin_hours_deposit_detail(self):
        """
        后台-存款订单利息明细统计 活期一小时计算一次
        FlexibleDepositJobHandler
        :return:
        """
        pass

    @skip
    def test_admin_day_deposit_detail(self):
        """
        后台-存款订单利息明细统计 定期一天算一次
        DepositJobHandler
        :return:
        """
        pass

    @skip
    def test_admin_flexible_period(self):
        """
        后台-活期存款周期统计 一小时计算一次
        FlexiblePeriodJobHandler
        :return:
        """
        pass

    @skip
    def test_admin_deposit_period(self):
        """
        后台-定期存款周期统计 00点00分00秒执行
        DepositPeriodJobHandler
        :return:
        """
        pass

    @skip
    def test_admin_flexible_user_period(self):
        """
        后台-平台用户总收益统计 活期一小时计算一次
        FlexibleUserPeriodJobHandler
        :return:
        """
        pass

    @skip
    def test_admin_deposit_profit(self):
        """
        后台-平台用户总收益统计 定期 00点00分00秒执行
        DepositProfitJobHandler
        :return:
        """
        pass


if __name__ == '__main__':
    main()
