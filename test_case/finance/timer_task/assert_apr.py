# _*_ coding: utf-8 _*_
# Time:     2023/8/30 17:49
# Author:   Otter.Lin
# Describe:
from decimal import *

from utils.database.mysql_control import MysqlDB
from utils.logging.log_decorator import INFO
from utils.context_function.time import TimeUtils


class Income:
    def __init__(self):
        self.IS_PRINT_LOG = True
        self.__db = MysqlDB()
        self.__IS = IncomeSql()
        # 小数位数
        round_len = 10
        getcontext().prec = round_len
        self.r = self.__IS.x_round(round_len)
        # 平台利息差比
        self.platform_interest_difference_percent = self.__IS.interest_difference() / 100
        # 当前分钟
        self.current_min_start = TimeUtils().get_current_datetime('m') + ':00'

    def income_calculator(self):

        if self.IS_PRINT_LOG: INFO.logger.info('平台息差比：%s' % self.platform_interest_difference_percent)

        # 借款方当前分钟的名义利息收入
        debtor_min_interest = self.__IS.debtor_min_interest() / 365 / 24 / 60
        if self.IS_PRINT_LOG: INFO.logger.info('借款方当前分钟的名义利息收入：%s' % str(debtor_min_interest))

        # 定期存款当前分钟的应付利息(基础利率，排除奖励利率) = 定期存款今天的应付利息 / 24 / 60
        deposit_min_due_interest = self.__IS.deposit_min_due_interest() / 365 / 24 / 60
        if self.IS_PRINT_LOG: INFO.logger.info('定期存款当前分钟的应付利息：%s' % deposit_min_due_interest)

        # 活期存款当前分钟的应付基础利息 = 活期存款在16:21:00时的余额*基础利率/365/24/60
        flexible_min_due_interest = self.__IS.flexible_min_due_interest() / 365 / 24 / 60
        if self.IS_PRINT_LOG: INFO.logger.info('活期存款当前分钟的应付基础利息：%s' % flexible_min_due_interest)

        # 平台当前分钟的名义息差 =（借款方当前分钟的名义利息收入 - 定期存款当前分钟的应付利息 - 活期存款当前分钟的应付基础利息）
        platform_min_interest_difference = debtor_min_interest - deposit_min_due_interest - flexible_min_due_interest
        if self.IS_PRINT_LOG: INFO.logger.error('平台当前分钟的名义息差：%s' % platform_min_interest_difference)

        # 每单活期存款的已申购的生效额度【总和】
        flexible_effective_limit_sum = self.__IS.flexible_effective_limit_sum()
        if self.IS_PRINT_LOG: INFO.logger.warning(
            '每单活期存款的已申购的生效额度【总和】:' + str(flexible_effective_limit_sum))
        # 第一次计算的活期存款当前分钟的应付奖励利率 = 平台当前分钟的名义息差 * (1 – 公司息差利润比例) / SUM(每单活期存款的已申购的生效额度)
        try:
            first_flexible_min_due_award_rate = platform_min_interest_difference * Decimal((
                    1 - self.platform_interest_difference_percent)) / flexible_effective_limit_sum
        except DivisionByZero:
            first_flexible_min_due_award_rate = Decimal('0.0')
        if self.IS_PRINT_LOG: INFO.logger.info(
            '第一次计算的活期存款当前分钟的应付奖励利率：%s' % first_flexible_min_due_award_rate)

        """
        正式的活期存款当前分钟的应付奖励利率 = 两者之前的最小值（第一次计算的活期存款当前分钟的应付奖励利率 和 奖励利率上限） 
        """
        # 每分钟奖励利率上限
        flexible_min_award_rate_limit = self.__IS.flexible_min_award_rate_limit() / 365 / 24 / 60
        if self.IS_PRINT_LOG: INFO.logger.info('每分钟奖励利率上限：%s' % flexible_min_award_rate_limit)
        if first_flexible_min_due_award_rate < 0:
            prod_flexible_min_due_award_rate = 0
        elif first_flexible_min_due_award_rate < flexible_min_award_rate_limit:
            prod_flexible_min_due_award_rate = first_flexible_min_due_award_rate
        else:
            prod_flexible_min_due_award_rate = flexible_min_award_rate_limit
        if self.IS_PRINT_LOG: INFO.logger.info(
            '正式的活期存款当前分钟的应付奖励利率：%s' % prod_flexible_min_due_award_rate)

        # 活期存款当前分钟的应付奖励利息=正式的活期存款当前分钟的应付奖励利率* SUM(每单活期存款的已申购的生效额度)
        flexible_min_pay_award_interest = prod_flexible_min_due_award_rate * flexible_effective_limit_sum
        if self.IS_PRINT_LOG: INFO.logger.info('活期存款当前分钟的应付奖励利息：%s' % flexible_min_pay_award_interest)

        """
        活期产品当天每分钟APR = （活期存款当前分钟的应付奖励利息+活期存款当前分钟的应付基础利息）/ 活期存款当前分钟的实际总余额
        """
        if self.IS_PRINT_LOG: INFO.logger.error('当前时间：%s' % self.current_min_start)
        # 活期存款当前分钟的实际总余额
        flexible_min_sum_amount = self.__IS.flexible_sum_amount()
        if self.IS_PRINT_LOG: INFO.logger.error('活期存款当前分钟的实际总余额：%s' % flexible_min_sum_amount)
        # 活期产品当天每分钟APR
        flexible_min_apr = (flexible_min_pay_award_interest + flexible_min_due_interest) / flexible_min_sum_amount
        if self.IS_PRINT_LOG: INFO.logger.error('活期产品当天每分钟APR：%s' % flexible_min_apr)

        """
        活期产品当天每分钟年化APR = （活期存款当前分钟的应付奖励利息+活期存款当前分钟的应付基础利息）/ 活期存款当前分钟的实际总余额 * 60 * 24 * 365
        """
        flexible_min_year_apr = ((flexible_min_pay_award_interest + flexible_min_due_interest) /
                                 self.__IS.flexible_sum_amount() * 60 * 24 * 365)

        if self.IS_PRINT_LOG: INFO.logger.error('活期产品当天每分钟年化APR：%s' % flexible_min_year_apr)

        if self.IS_PRINT_LOG: INFO.logger.error('参考基础利率和：%s' % (flexible_min_year_apr * 100))
        if self.IS_PRINT_LOG: INFO.logger.error(
            '我的奖励利率：%s' % (prod_flexible_min_due_award_rate * 100 * 365 * 24 * 60))
        # 断言数据
        assert_data = self.__IS.assert_data()
        if self.IS_PRINT_LOG: INFO.logger.info('数据库数据：' + str(assert_data['base_apr']))
        if self.IS_PRINT_LOG: INFO.logger.info('数据库数据：' + str(assert_data['award_apr']))
        return flexible_min_year_apr, prod_flexible_min_due_award_rate


class IncomeSql:
    def __init__(self):
        self.__db = MysqlDB()
        self.base_apr = 0.01
        self.d_30_apr = 0.08
        self.d_90_apr = 0.1
        self.d_30_real_apr = 0.06
        self.award_apr_limit = 0.06
        # 借款
        self.borrower_amount = 200000
        self.borrower_apr = 0.12
        # 活期
        self.flexible_sum = 125000 + 2000 + 5000
        # 生效额度
        self.flexible_limit_sum = 3000 + 2000 + 3000
        # 定期
        self.deposit_30_sum = 6000 + 80000
        self.deposit_90_sum = 40000 + 4680

    @staticmethod
    def x_round(x: int):
        ro = "0."
        for _ in range(0, x):
            ro += '0'
        return ro

    def interest_difference(self):
        # 息差比
        temp = self.__db.query(
            sql='select interest_difference from superex_finance.platform_interest_difference'
        )[0]['interest_difference']
        # return 60
        return temp

    def debtor_min_interest(self):
        # 借款方当前分钟的名义利息收入
        temp = self.__db.query(
            sql='select IFNULL(sum(amount*base_apr/100),0) as sum_ar_interest '
                'from superex_finance.loan where state in (0,2)'
        )[0]['sum_ar_interest']
        # return Decimal(self.borrower_amount * self.borrower_apr)
        return temp

    def deposit_min_due_interest(self):
        # 定期存款当前分钟的应付利息(基础利率，排除奖励利率)
        temp = self.__db.query(
            sql='select IFNULL(sum(a.amount * b.base_apr/100),0) as s from superex_finance.deposit as a '
                'LEFT JOIN superex_finance.product as b on b.id=a.product_id '
                'where a.type = 1 and a.state = 1 '
        )[0]['s']
        # return Decimal(self.deposit_30_sum * self.d_30_real_apr + self.deposit_90_sum * self.d_90_apr)
        return temp

    def flexible_min_due_interest(self):
        # 活期存款在当前的应付【利息】
        sql = f'''select IFNULL(sum(a.amount * b.base_apr/100),0) as s from superex_finance.deposit as a 
               LEFT JOIN superex_finance.product as b on b.id=a.product_id 
               where a.type = 0 and a.state = 1 '''
        temp = self.__db.query(sql=sql)[0]['s']
        # return Decimal(self.flexible_sum * self.base_apr)
        return temp

    def flexible_effective_limit_sum(self):
        # 每单活期存款的已申购的生效额度【总和】
        sum_amount = 0
        temp = self.__db.query(
            sql='select a.amount,b.amount_quota from superex_finance.deposit as a '
                'LEFT JOIN superex_finance.product as b on b.id=a.product_id '
                'where a.type = 0 and a.state = 1'
        )
        for item in temp:
            if item['amount'] < item['amount_quota']:
                one_amount = item['amount']
            else:
                one_amount = item['amount_quota']
            sum_amount += one_amount
        # return self.flexible_limit_sum
        return sum_amount

    def flexible_min_award_rate_limit(self):
        # 活期产品奖励利率上限
        sql = f'''select b.award_apr/100 as award_apr from superex_finance.deposit as a 
                       LEFT JOIN superex_finance.product as b on b.id=a.product_id 
                       where a.type = 0 and a.state = 1 '''
        temp = self.__db.query(sql=sql)[0]['award_apr']
        # return Decimal(self.award_apr_limit)
        return temp

    def flexible_sum_amount(self):
        # 活期存款在当前存款
        sql = f'''select IFNULL(sum(a.amount),0) as s from superex_finance.deposit as a 
               LEFT JOIN superex_finance.product as b on b.id=a.product_id 
               where a.type = 0 and a.state = 1 '''
        temp = self.__db.query(sql=sql)[0]['s']
        # return Decimal(self.flexible_sum)
        return temp

    def assert_data(self):
        sql = 'select base_apr,award_apr from superex_finance.apr_trend order by id desc limit 1 '
        temp = self.__db.query(sql=sql)[0]
        return temp


if __name__ == '__main__':
    t = Income()
    t.income_calculator()


