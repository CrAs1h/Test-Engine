# _*_ coding: utf-8 _*_
# Time:     2023/9/3 15:25
# Author:   Otter.Lin
# Describe:
from time import sleep
from decimal import *

from utils.logging.log_decorator import INFO

from unittest import TestCase, main, skip
from utils.database.mysql_control import MysqlDB
from utils.database.redis_control import RedisHandler
from utils.context_function.time import TimeUtils


class T(TestCase):
    """
    PYTHON脚本数据用【绿色INFO】
    开发数据库执行数据用【黄色WARING】输出
    断言左侧为【开发数据】，右侧为【脚本计算数据】
    # todo 关于ACCOUNT表的断言可能有点问题
    """

    @classmethod
    def setUpClass(cls):
        cls.db = MysqlDB()
        cls.redis = RedisHandler()
        cls.current_min_start = TimeUtils().get_current_datetime('m') + ':00'
        cls.current_min_end = TimeUtils().get_current_datetime('m') + ':59'

        cls.current_hours_start = TimeUtils().get_current_datetime('h') + ':00:00'
        cls.current_hours_end = TimeUtils().get_current_datetime('h') + ':59:59'
        cls.current_day_start = TimeUtils().get_current_datetime('D') + ' 00:00:00'
        cls.current_day_end = TimeUtils().get_current_datetime('D') + ' 23:59:59'

        _apr_sql = ("select base_apr/100 as base_apr,award_apr/100 as award_apr "
                    "from superex_finance.apr_trend order by id desc limit 1")
        re = cls.db.query(_apr_sql, 'only')

        cls.min_base_year_apr = re['base_apr']
        cls.min_award_year_apr = re['award_apr']
        cls.min_sum_year_apr = re['base_apr'] + re['award_apr']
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
        # 操作前用户币币资产
        cls.before_bb_account_list = None

    def setUp(self) -> None:
        """
        执行每一段测试用例实时获取平台账户资产信息
        :return:
        """
        INFO.logger.warning('当前时间：' + TimeUtils().get_current_datetime('s'))
        T.platform_capital_account = self.db.query("select * from superex_finance.platform_account "
                                                   "where operation = 0 and currency='usdt'", 'only')['balance']
        T.platform_interest_account = self.db.query("select * from superex_finance.platform_account "
                                                    "where operation = 1 and currency='usdt'", 'only')['balance']
        T.platform_property_capital_account = self.db.query("select * from superex_finance.platform_account "
                                                            "where operation = 2 and currency='usdt'",
                                                            'only')['balance']
        T.platform_property_interest_account = self.db.query(
            "select * from superex_finance.platform_account where operation = 3 and currency='usdt'",
            'only')['balance']
        T.platform_interest_difference_account = self.db.query(
            "select * from superex_finance.platform_account where operation = 4 and currency='usdt'",
            'only')['balance']

        INFO.logger.info('平台本金账户:' + str(self.platform_capital_account))
        INFO.logger.info('利息垫付账户:' + str(self.platform_interest_account))
        INFO.logger.info('平台理财本金账户:' + str(self.platform_property_capital_account))
        INFO.logger.info('平台理财利息账户:' + str(self.platform_property_interest_account))
        INFO.logger.info('公司息差收入账户:' + str(self.platform_interest_difference_account))

        # 用户资产列表
        t = dict()
        user_account_list = self.db.query("select * from superex_finance.account where currency='usdt'")
        for user_account in user_account_list:
            t[str(user_account['user_id'])] = user_account
        T.before_account_list = t

        # 获取用户币币账户信息
        query_account_list_sql = ("select b.user_id,b.available,b.frozen from superex_finance.account as a "
                                  "LEFT JOIN `superex_trade`.spot_user_assets as b on a.user_id=b.user_id "
                                  "where b.currency = 'usdt'")
        # 用户币币账户资产列表
        before_bb_account_list = dict()
        query_account_list = self.db.query(query_account_list_sql)
        for account in query_account_list:
            before_bb_account_list[str(account['user_id'])] = account
        T.before_bb_account_list = before_bb_account_list

    @skip
    def test_min_flexible_year_percent(self):
        """
        FinanceFlexibleAprJobHandler
        每分钟活期年化率任务
        # 依赖 assert_apr.py 这个结果
        :return:
        """
        result = self.db.query('select * from superex_finance.apr_trend ORDER BY id desc LIMIT 1 ', 'only')
        db_base_apr = result['base_apr']
        db_award_apr = result['award_apr']
        r_base_apr = Decimal(self.redis.get_key('finance:minuteBaseApr'))
        r_award_apr = Decimal(self.redis.get_key('finance:minuteAwardApr'))
        # 校验数据库和REDIS值是否相等
        assert '{:.8f}'.format(db_award_apr) == '{:.8f}'.format(r_award_apr)
        assert '{:.8f}'.format(db_base_apr) == '{:.8f}'.format(r_base_apr)

    @skip
    def test_min_flexible_interest(self):
        """
        每分钟活期收益计算
        FinanceFlexibleProfitJobHandler
        :return:
        """
        result = self.db.query(f'select * from superex_finance.flexible_minute_log '
                               f"where create_time>='{self.current_min_start}' "
                               f"and create_time<='{self.current_min_end}'")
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
            amount = user_info['amount']
            assert item['currency'] == 'usdt'
            assert item['balance'] == amount, '本金金额断言错误'
            # todo 有问题
            assert item['apr'] == self.min_base_year_apr, '每分钟年化利率错误'

            if amount > user_info['award_quota']:
                quota_amount = user_info['award_quota']
            else:
                quota_amount = amount

            interest = amount * self.min_base_year_apr + quota_amount * self.min_award_year_apr
            assert item['profit_balance'] == interest, '每分钟收益额错误'
            assert item['state'] == 0

    @skip
    def test_hour_flexible_interest_send(self):
        """
        每小时活期收益发放任务 每小时的第50秒
        FinanceFlexibleHourSendJobHandler
        断言逻辑：
        - 获取总账户资产信息
        - 获取用户涉及到需要发放利息的账户信息
        - 获取需要发放记录
        - 执行定时
        - 断言上面两个表
        - 只判断ACCOUNT 和   platform_account  flexible_minute_log
        - account_transaction 不看
        - 开发发放收益是统计用户当前小时的和的利息数据  不是按照LOG表一笔一笔发   按照每个用户每小时的求和总数发
        :return:
        """
        # 设置计算精度
        getcontext().prec = 20
        INFO.logger.info(self.current_hours_start)
        INFO.logger.info(self.current_hours_end)

        # 断言之前未发放的记录
        sql = (f'select * from superex_finance.flexible_minute_log '
               f"where state=0 and minute_time<'{self.current_hours_start}'")

        assert len(self.db.query(sql)) == 0, '存在之前未发放的记录'

        _amount_sql = (f'select sum(profit_balance) as sum_profit_balance from superex_finance.flexible_minute_log '
                       f"where state=0 and minute_time>='{self.current_hours_start}' "
                       f"and minute_time<='{self.current_hours_end}'"
                       )
        # 代发放利息总额
        interest_amount = self.db.query(_amount_sql, 1)['sum_profit_balance']
        INFO.logger.info('应发总额:' + str(interest_amount))

        # todo 这里放触发定时任务的接口，触发后等待一会开始执行
        input('等待请求接口')

        # 执行后的用户资产列表
        after_account_list = dict()
        after_user_account_list = self.db.query("select * from superex_finance.account where currency='usdt'")
        for after_user_account in after_user_account_list:
            after_account_list[str(after_user_account['user_id'])] = after_user_account

        after_platform_interest_account = self.db.query(
            "select * from superex_finance.platform_account where operation = 3 and currency='usdt'",
            'only')['balance']
        """
        开始断言
        """
        INFO.logger.warning('开始断言')

        # 待发放的信息
        _sql = (f'select user_id,sum(profit_balance) as sum_profit_balance '
                f'from superex_finance.flexible_minute_log '
                f"where state=0 and create_time>'{self.current_hours_start}' "
                f"and create_time<'{self.current_hours_end}' "
                f'GROUP BY user_id ')
        for item in self.db.query(_sql):
            user_id = str(item['user_id'])
            # 增加用户资产
            balance = self.before_account_list[user_id]['balance'] + item['sum_profit_balance']
            message = "{} is not equal to {}".format(after_account_list[user_id]['balance'], balance)
            assert after_account_list[user_id]['balance'] == balance, message
            # 下面两个资产应该不变
            assert self.before_account_list[user_id]['flexible_balance'] == self.before_account_list[user_id][
                'flexible_balance']
            assert self.before_account_list[user_id]['frozen_balance'] == self.before_account_list[user_id][
                'frozen_balance']

            # 断言LOG状态
            _log_sql = f'select * from superex_finance.flexible_minute_log where state=1 and id={item["id"]}'
        # 断言log 表是否更改状态
        assert_log_sql = (f"select * from superex_finance.flexible_minute_log "
                          f"where state=0 and create_time>'{self.current_hours_start}' "
                          f"and create_time<'{self.current_hours_end}' ")
        assert len(self.db.query(assert_log_sql)) == 0

        # 最后在循环外断言总账户
        platform_balance = self.platform_property_interest_account - interest_amount
        assert after_platform_interest_account == platform_balance

    # @skip
    def test_day_flexible_year_p(self):
        """
        每天活期年化率任务
        FinanceDailyAprCalculateAndSaveJobHandler
        按照分钟活期年化率根据天数统计求和
        # 断言了条数和求和
        apr_trend
        apr_trend_daily
        :return:
        """
        result = self.db.query(f"select sum(base_apr+award_apr) as sum_apr from superex_finance.apr_trend "
                               f"where create_time >='{self.current_day_start}' "
                               f"and create_time<='{self.current_day_end}'", 'only')
        # todo 需要执行定时
        input("请执行定时")
        assert_result = self.db.query(f"select * from superex_finance.apr_trend_daily "
                                      f"where create_time>'{self.current_day_start}'", 'only')
        assert assert_result['apr'] == result['sum_apr']

    @skip
    def test_day_deposit_interest(self):
        """
        每天定期收益任务【每天的第40秒】
        FinanceFixedProfitJobHandler
        :return:
        断言逻辑：
        - 获取总账户资产信息
        - 获取用户涉及到需要发放利息的账户信息
        - 获取定期产品的收益以及利率
        - 执行定时
        - 重新获取上面的数据 作为断言数据
        - account 表资产增加
        # todo 测试不够扣的情况
        - platform_account 资产减少平台理财利息账户【3】【platform_property_interest_account】，
                            如果出现不够扣的情况会停止操作不会出现负数
        - 只断言上面数据，同一事务，不断言交易明细表
        """
        # 设置计算精度
        getcontext().prec = 20
        # 获取用户存款信息
        # 如果定期存款到期后，平台没有给他发本金，赎回中发不发利息 dev不发！  老胡说过不发
        # 奖励利率是否产生计息  dev  定期不计息
        # 关于冻结： 冻结只是赎回的时候冻结，利息照常发放

        # todo 关于定期的发放时间我这里没有判断
        deposit_list_sql = (f'select a.user_id,a.amount,a.frozen,b.base_apr as base_apr,b.award_apr,b.award_quota '
                            f'from superex_finance.deposit as a '
                            f'LEFT JOIN superex_finance.product as b on b.id=a.product_id '
                            f'where a.type = 1 and a.state = 1')
        deposit_list = self.db.query(deposit_list_sql)

        # todo 这里放触发定时任务的接口，触发后等待一会开始执行
        sleep(0.1)

        # 执行后的用户资产列表
        after_account_list = dict()
        after_user_account_list = self.db.query("select * from superex_finance.account where currency='usdt'")
        for after_user_account in after_user_account_list:
            after_account_list[str(after_user_account['user_id'])] = after_user_account

        after_platform_interest_account = self.db.query(
            "select * from superex_finance.platform_account where operation = 3 and currency='usdt'",
            'only')['balance']
        """
        开始断言
        """
        for _deposit in deposit_list:
            user_id = str(_deposit['user_id'])
            # 计算预计利息
            assert_interest = (_deposit['amount'] - _deposit['frozen']) * _deposit['base_apr'] / 100 / 365 / 24
            user_balance = self.before_account_list[user_id]['balance'] + assert_interest
            # TODO 暂时不断言
            t = after_account_list[user_id]['balance']
            assert t == user_balance
            # 下面两个资产应该不变
            assert self.before_account_list[user_id]['flexible_balance'] == after_user_account_list[user_id][
                'flexible_balance']
            assert self.before_account_list[user_id]['frozen_balance'] == after_user_account_list[user_id][
                'frozen_balance']
        #     用SQL计算保留20位小数
        assert_platform_sum_sql = (f'select ROUND(sum(a.amount*b.base_apr/100/365/24),20) as sum_interest '
                                   f'from superex_finance.deposit as a '
                                   f'LEFT JOIN superex_finance.product as b on b.id=a.product_id '
                                   f'where a.type = 1 and a.state = 1')
        assert_platform_sum = self.db.query(assert_platform_sum_sql)[0]['sum_interest']
        platform_balance = self.platform_property_interest_account - assert_platform_sum
        assert after_platform_interest_account == platform_balance

    @skip
    def test_day_check_no_send_interest(self):
        """
        每天检查未发放收益  45 0 0 * * ?
        FinanceUnissuedCheckJobHandler
        # todo 按照订单类型分开检查  是活期还是定期
        - 目前检查天数为 7 天超过 7天将不被执行
        - 先检查哪些订单要被执行
        - 只判断ACCOUNT 和   platform_account  flexible_minute_log
        :return:
        """
        # 因为涉及到定期活期一起处理这里做一个暂存变量{id:{balance:111,flexible_balance:2222,frozen_balance:3333}}
        account_data = dict()
        for _key, _value in self.before_account_list.items():
            temp = dict()
            temp['balance'] = _value["balance"]
            temp['flexible_balance'] = _value['flexible_balance']
            temp['frozen_balance'] = _value['frozen_balance']
            account_data[str(_key)] = temp
        # 先活期
        # 筛选出要被执行的记录
        from utils.context_function.time import TimeUtils
        t = TimeUtils().calculate_later_datetime(days=-7)[:11]
        start_time = t + '00:00:00'
        end_time = t + '23:59:59'

        _miss_order_sql = (f"select user_id,sum(profit_balance) from superex_finance.flexible_minute_log "
                           f"where state=0 and create_time>='{start_time}' and create_time<='{end_time}'")
        # 代发放的订单
        miss_order_list = self.db.query(_miss_order_sql)

        _amount_sql = (f'select sum(profit_balance) as sum_profit_balance from superex_finance.flexible_minute_log '
                       f"where state=0 and "
                       f"create_time>='{start_time}' and create_time<='{end_time}'")
        # 代发放利息总额
        interest_amount = self.db.query(_amount_sql, 1)['sum_profit_balance']

        INFO.logger.info('应发总额:' + str(interest_amount))

        # todo 这里放触发定时任务的接口，触发后等待一会开始执行
        input('等待请求接口')

        # 执行后的用户资产列表
        after_account_list = dict()
        after_user_account_list = self.db.query("select * from superex_finance.account where currency='usdt'")
        for after_user_account in after_user_account_list:
            after_account_list[str(after_user_account['user_id'])] = after_user_account

        after_platform_interest_account = self.db.query(
            "select * from superex_finance.platform_account where operation = 3 and currency='usdt'",
            'only')['balance']

        # 计算活期利息
        for item in miss_order_list:
            user_id = str(item['user_id'])
            # TODO 暂时注释
            _balance = account_data[user_id]['balance'] + item['sum_profit_balance']

        # 活期需要扣除的平台资金
        platform_balance = self.platform_property_interest_account - interest_amount

        # todo 开发读的 account_transaction 这肯定有问题！
        _account_log_sql = (f"select * from superex_finance.account_transaction where currency='usdt' "
                            f"and operation=3 and create_time>='{self.current_day_start}' "
                            f"and create_time<='{self.current_day_end}' ")
        # 查看是否存在未发放的定期记录

        deposit_list_sql = (f'select a.user_id,a.amount,a.frozen,b.base_apr as base_apr,b.award_apr,b.award_quota '
                            f'from superex_finance.deposit as a '
                            f'LEFT JOIN superex_finance.product as b on b.id=a.product_id '
                            f'where a.type = 1 and a.state = 1')

        # todo 这里有性能问题 看开发怎么改暂时不进行修改

        assert after_platform_interest_account == platform_balance

    @skip
    def test_day_check_redemption(self):
        """
        每天检查定期提前赎回到期任务【每天0点45分】
        FinanceFixedPreRedemptionCheckJobHandler
        :return:
        - 定期产品只能全部赎回
        - 定期产品在赎回的时候会扣回利息部分
        - platform_property_capital_account
        """

        from utils.context_function.time import TimeUtils
        t = TimeUtils().calculate_later_datetime(days=-5)[:11]
        start_time = t + '00:00:00'

        _check_order_sql = (f"select * from superex_finance.deposit_redemption where type=1 and state=0 "
                            f"and create_time<= '{start_time}'")
        redemption_order = self.db.query(_check_order_sql)

        # todo 执行定时任务
        input('123232')

        # 执行后的用户资产列表
        after_account_list = dict()
        after_user_account_list = self.db.query("select * from superex_finance.account where currency='usdt'")
        for after_user_account in after_user_account_list:
            after_account_list[str(after_user_account['user_id'])] = after_user_account

        # 执行后的用户[BB]资产列表
        _query_account_list_sql = ("select b.user_id,b.available,b.frozen from superex_finance.account as a "
                                   "LEFT JOIN `superex_trade`.spot_user_assets as b on a.user_id=b.user_id "
                                   "where b.currency = 'usdt'")
        after_bb_account_list = dict()
        _query_account_list = self.db.query(_query_account_list_sql)
        for account in _query_account_list:
            after_bb_account_list[str(account['user_id'])] = account
        sum_platform_amount = self.platform_property_capital_account
        # 开始断言
        for _order in redemption_order:
            user_id = str(_order['user_id'])
            assert self.before_account_list[user_id]['balance'] == after_user_account_list[user_id]['balance']
            assert self.before_account_list[user_id]['flexible_balance'] == after_user_account_list[user_id][
                'flexible_balance']
            assert self.before_account_list[user_id]['frozen_balance'] == after_user_account_list[user_id][
                'frozen_balance']
            after_amount = self.before_bb_account_list[user_id]['balance'] + _order['amount']

            assert after_account_list[user_id]['balance'] == after_amount

            # 断言存款表的信息
            _assert_deposit_sql = (f"SELECT * from superex_finance.deposit "
                                   f"where type=1 and state=3 and id='{_order['deposit_id']}'")
            assert len(self.db.query(_assert_deposit_sql)) == 1
            # 断言赎回表
            _assert_redemption_sql = (f"select * from superex_finance.deposit_redemption "
                                      f"where type=1 and state=1 and deposit_id='{_order['deposit_id']}'")
            assert len(self.db.query(_assert_redemption_sql)) == 1
            # 计算最后的总额
            sum_platform_amount -= _order['amount']

        after_platform_interest_account = self.db.query(
            "select * from superex_finance.platform_account where operation = 2 and currency='usdt'",
            'only')['balance']
        assert sum_platform_amount == after_platform_interest_account

    @skip
    def test_day_deposit_check_overdue(self):
        """
        每天检查定期存款是否到期任务【每天的第35秒】
        FinanceDeadlineCheckJobHandler
        断言逻辑
        # todo 钱不够的情况
        - 获取定期账户信息  判断投资时间 + 期限 是否大于当前时间
        - 获取账户信息平台理财本金账户【2】 platform_property_capital_account
        - 获取币币账户余额 spot_user_assets
        # todo 是否自动转活期存款（0:自动转入现货账户，1：转活期存款订单）
        - 知道赎回后的资金走向
        - 执行定时
        - 重新获取上面的数据 作为断言数据
        - account 用户表资产减少
        - 平台理财本金账户资金减少
        - 修改存款表状态
        - 增加 deposit_redemption 表记录
        - spot_user_assets 表金额增加
        # todo 如果是活期账户还要测账户完全不存在的情况，如果存在测累加
        :return:
        """
        from utils.context_function.time import TimeUtils
        ti = TimeUtils()
        # 影响后面活期存款 购买的断言
        now_time = ti.calculate_later_datetime()
        # 设置计算精度
        getcontext().prec = 20
        # 标记时间用来判断有没有新的活期购买

        # 获取用户定期存款信息
        deposit_list_sql = (f'select a.user_id,a.amount,b.day_limit,a.state,a.is_renew,a.id,a.create_time '
                            f'from superex_finance.deposit as a '
                            f'LEFT JOIN superex_finance.product as b on b.id=a.product_id '
                            f'where a.type = 1 and a.state = 1')
        deposit_list = self.db.query(deposit_list_sql)

        # 获取用户币币账户信息
        query_account_list_sql = ("select b.user_id,b.available,b.frozen from superex_finance.account as a "
                                  "LEFT JOIN `superex_trade`.spot_user_assets as b on a.user_id=b.user_id "
                                  "where b.currency = 'usdt'")
        # 用户币币账户资产列表
        before_bb_account_list = dict()
        query_account_list = self.db.query(query_account_list_sql)
        for account in query_account_list:
            before_bb_account_list[str(account['user_id'])] = account

        # 获取{活期}账户存款信息 {所有的}
        before_flexible_account_list = dict()
        flexible_sql = 'select * from superex_finance.deposit where type=0'
        query_flexible_account_list = self.db.query(flexible_sql)
        for flexible_account in query_flexible_account_list:
            before_flexible_account_list[str(flexible_account['user_id'])] = flexible_account

        # todo 这里放触发定时任务的接口，触发后等待一会开始执行
        input()

        after_flexible_account_list = dict()
        after_flexible_sql = 'select * from superex_finance.deposit where type=0'
        query_after_flexible_account_list = self.db.query(after_flexible_sql)
        for _item in query_after_flexible_account_list:
            after_flexible_account_list[str(_item['user_id'])] = _item

        # 执行后的用户资产列表
        after_account_list = dict()
        after_user_account_list = self.db.query("select * from superex_finance.account where currency='usdt'")
        for after_user_account in after_user_account_list:
            after_account_list[str(after_user_account['user_id'])] = after_user_account

        # 执行后的用户[BB]资产列表
        after_bb_account_list = dict()
        _query_account_list = self.db.query(query_account_list_sql)
        for account in _query_account_list:
            after_bb_account_list[str(account['user_id'])] = account

        # 执行后的用户平台资产
        after_platform_property_capital_account = self.db.query(
            "select * from superex_finance.platform_account where operation = 2 and currency='usdt'",
            'only')['balance']
        """
        开始断言
        """
        # 平台需要支出的总金额
        sum_principal = Decimal('0.0')

        for _deposit in deposit_list:
            deposit_id = str(_deposit['id'])
            user_id = str(_deposit['user_id'])
            # 本金金额
            principal = _deposit['amount']
            # 期限
            day_limit = _deposit['day_limit']
            # 到期时间
            end_time = ti.calculate_datetime(_deposit['create_time'], days=day_limit)
            if self.current_min_end < end_time:
                # 未到期不进行操作
                continue
            # todo 下面这个状态没有判断
            # 是否自动转活期存款（0:自动转入现货账户，1：转活期存款订单）
            if _deposit['is_renew'] == 0:
                # 合计本金【如果是转活期存款订单这边不用增加】
                sum_principal += principal
                # 减少
                current_user_balance = self.before_account_list[user_id]['balance'] - principal
                # 断言退还本金后的资产
                assert after_account_list[user_id]['balance'] == current_user_balance
                # 用户下面两个资产应该不变
                assert self.before_account_list[user_id]['flexible_balance'] == after_bb_account_list[user_id][
                    'flexible_balance']
                assert self.before_account_list[user_id]['frozen_balance'] == after_bb_account_list[user_id][
                    'frozen_balance']

                # 断言用户币币账户资产  [增加]
                assert before_bb_account_list[user_id]['available'] + principal == after_bb_account_list[user_id][
                    'available']
                # 冻结不变
                assert before_bb_account_list[user_id]['frozen'] + principal == after_bb_account_list[user_id][
                    'frozen']

                # 断言存款订单状态
                deposit_order_sql = f"select * from superex_finance.deposit where id='{deposit_id}' and state=3"
                assert len(self.db.query(deposit_order_sql)) == 1

                # 断言【赎回表状态】
                redemption_sql = (f"select * from superex_finance.deposit_redemption "
                                  f"where deposit_id='{deposit_id}' and currency='usdt' and day_limit='{day_limit}' "
                                  f"and state=1 and amount='{str(principal)}'")
                assert len(self.db.query(redemption_sql)) == 1

                # 转到BB账户end
            elif _deposit['is_renew'] == 1:
                # 用户资产都不变
                assert self.before_account_list[user_id]['balance'] == after_account_list[user_id]['balance']
                assert self.before_account_list[user_id]['flexible_balance'] == after_bb_account_list[user_id][
                    'flexible_balance']
                assert self.before_account_list[user_id]['frozen_balance'] == after_bb_account_list[user_id][
                    'frozen_balance']

                """
                兼容用户可能存在之前没有活期账户的情况
                """
                try:
                    before_amount = before_flexible_account_list[user_id]['amount']
                except KeyError:
                    before_amount = Decimal('0.0')
                # 加上以前的资产
                after_amount = before_amount + principal
                assert after_flexible_account_list[user_id]['amount'] == after_amount

                # 断言申购表
                purchase_sql = (f"select * from superex_finance.deposit_purchase "
                                f"where currency='usdt' and amount='{str(principal)}' "
                                f"and type=1 and create_time>'{now_time}'")
                assert len(self.db.query(purchase_sql)) > 0
                # todo 如果用户有两笔定期同时到期这个断言有问题，无法判断
                # todo 多了少了都不知道
                # todo 没做完  这个要在定时之前查询
                # select a.user_id,b.order_id,a.day_limit,a.amount,a.frozen,c.base_apr as base_apr,c.award_apr,c.award_quota, b.operation,b.create_time
                # from superex_finance.deposit as a LEFT JOIN (select order_id,operation,create_time from superex_finance.account_transaction where currency='usdt'
                #                             and create_time>='2023-9-5 00:00:00'
                #                             and create_time<='2023-9-5 23:59:59') as b on b.order_id = a.deposit_purchase_id
                #
                # LEFT JOIN superex_finance.product as c on c.id=a.product_id
                # where a.type = 1 and a.state = 1 and a.deposit_purchase_id='220616530024673280'
                # todo 查询需要待还的定期
                # todo 循环判断为空的 增加  账户余额
                # todo 重新获取新的还款数据
                # todo 断言状态
                # 转到活期end
            else:
                raise AssertionError(f'is_renew未被定义的状态:{_deposit["is_renew"]}')

        # 循环外最终断言总的资产
        platform_balance = self.platform_property_capital_account - sum_principal
        assert after_platform_property_capital_account == platform_balance


if __name__ == '__main__':
    main()
