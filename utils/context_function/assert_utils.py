# _*_ coding: utf-8 _*_
# Time:     2023/9/3 15:25
# Author:   Otter.Lin
# Describe:
from decimal import Decimal
from utils.logging.log_decorator import INFO

from unittest import TestCase, main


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
        cls.db = MysqlDB()
        cls.redis = RedisHandler()
        # self.current_min_start = TimeUtils().get_current_datetime('m') + ':00'
        # self.current_min_end = TimeUtils().get_current_datetime('m') + ':59'
        # todo 目前时间定死
        cls.current_min_start = '2023-09-03 15:56:00'
        cls.current_min_end = '2023-09-03 15:56:59'
        income = Income().income_calculator()
        cls.min_base_year_apr = income[0]
        cls.min_award_year_apr = income[1]
        cls.min_sum_year_apr = income[0] + income[1]

    """
    除后台外的定时任务校验脚本
    """

    def test_min_flexible_year_percent(self):
        """
        FinanceFlexibleAprJobHandler
        每分钟活期年化率任务
        :return:
        """
        # TODO 还没有做自身的计算校验
        result = self.db.query('select * from superex_finance.apr_trend ORDER BY id desc LIMIT 1 ', 1)
        db_base_apr = result['base_apr']
        db_award_apr = result['award_apr']
        r_base_apr = Decimal(self.redis.get_key('finance:minuteBaseApr'))
        r_award_apr = Decimal(self.redis.get_key('finance:minuteAwardApr'))
        # 校验数据库和REDIS值是否相等
        assert '{:.8f}'.format(db_award_apr) == '{:.8f}'.format(r_award_apr)
        assert '{:.8f}'.format(db_base_apr) == '{:.8f}'.format(r_base_apr)

    def test_min_flexible_interest(self):
        """
        每分钟活期收益计算
        FinanceFlexibleProfitJobHandler
        :return:
        """
        # todo 这里的数据是每分钟算一次，然后一次插入很多条，在活期用户数量过大时可能出现问题
        result = self.db.query(f'select * from superex_finance.flexible_minute_log '
                               f'where create_time>="{self.current_min_start}" '
                               f'and create_time<="{self.current_min_end}"')
        assert len(result) != 0, '数据库当前分钟没有产生记录'
        INFO.logger.info(self.min_base_year_apr)
        INFO.logger.info(self.min_award_year_apr)
        for item in result:
            INFO.logger.warning(item)
            user_info = self.db.query('select a.user_id,a.amount,a.frozen, '
                                      'b.award_apr,b.award_quota,b.base_apr '
                                      'from superex_finance.deposit as a '
                                      'LEFT JOIN superex_finance.product as b on b.id=a.product_id '
                                      f'where a.type = 0 and a.state = 1 and a.user_id = {item["user_id"]}',
                                      'only'
                                      )
            assert item['currency'] == 'usdt'
            assert item['balance'] == user_info['amount'], '本金金额断言错误'
            # todo 当前计算错误先注释
            assert item['apr'] == self.min_sum_year_apr, '每分钟年化利率错误'
            # todo 我预判总额不变冻结增加，所以会影响最终利率
            assert item['profit_balance'] == (
                    user_info['amount'] - user_info['frozen']) * self.min_sum_year_apr, '每分钟收益额错误'
            assert item['state'] == 0

    def test_hour_flexible_interest_send(self):
        """
        每小时活期收益发放任务 每小时的第50秒
        FinanceFlexibleHourSendJobHandler
        :return:
        """
        pass

    def test_day_deposit_interest(self):
        """
        每天定期收益任务【每天的第40秒】
        FinanceFixedProfitJobHandler
        :return:
        """
        pass

    def test_day_deposit_check_overdue(self):
        """
        每天检查定期存款是否到期任务【每天的第35秒】
        FinanceDeadlineCheckJobHandler
        :return:
        """
        pass

    def test_min_flexible_apr(self):
        """
        每分钟活期年化率任务【30秒一次】
        FinanceFlexibleAprJobHandler
        :return:
        """
        pass

    def test_(self):
        """
        每天检查定期提前赎回到期任务【每天0点45分】
        FinanceFixedPreRedemptionCheckJobHandler
        :return:
        """
        pass

    """
        后台定时任务校验脚本
        """

    def test_admin_loan_delay(self):
        """
        后台-延期付息  0点00分10秒执行
        LoanStateDelayJobHandler
        :return:
        """
        pass

    def test_admin_loan_pay_interest(self):
        """
        后台-应付利息	00点0分15秒执行
        LoanArInterestJobHandler
        :return:
        """
        pass

    def test_admin_interest_flat(self):
        """
        后台-平台利息配平 23点59分50秒执行
        InterestFlatJobHandler
        :return:
        """
        pass

    def test_admin_principa_flat(self):
        """
        后台-平台本金配平 23点59分50秒执行
        PrincipalFlatJobHandler
        :return:
        """
        pass

    def test_admin_call_capital(self):
        """
        后台-资金使用情况统计 00点05分00秒执行
        CallCapitalJobHandler
        :return:
        """
        pass

    def test_admin_hours_deposit_detail(self):
        """
        后台-存款订单利息明细统计 活期一小时计算一次
        FlexibleDepositJobHandler
        :return:
        """
        pass

    def test_admin_day_deposit_detail(self):
        """
        后台-存款订单利息明细统计 定期一天算一次
        DepositJobHandler
        :return:
        """
        pass

    def test_admin_flexible_period(self):
        """
        后台-活期存款周期统计 一小时计算一次
        FlexiblePeriodJobHandler
        :return:
        """
        pass

    def test_admin_deposit_period(self):
        """
        后台-定期存款周期统计 00点00分00秒执行
        DepositPeriodJobHandler
        :return:
        """
        pass

    def test_admin_flexible_user_period(self):
        """
        后台-平台用户总收益统计 活期一小时计算一次
        FlexibleUserPeriodJobHandler
        :return:
        """
        pass

    def test_admin_deposit_profit(self):
        """
        后台-平台用户总收益统计 定期 00点00分00秒执行
        DepositProfitJobHandler
        :return:
        """
        pass


if __name__ == '__main__':
    main()
