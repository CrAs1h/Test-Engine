# _*_ coding: utf-8 _*_
# Time:     2023/10/12 9:41
# Author:   Otter.Lin
# Describe:
from time import sleep
from decimal import Decimal

from json import dumps
from requests import post
import allure
import pytest

from utils.database.model.spot import ModelSpot
from utils.database.model.trade import ModelTrade
from utils.database.model.broker_rebate import ModelBrokerRebate
from utils.database.model.broker import ModelBroker, BrokerReport
from utils.database.model.user_center import ModelUserCenter
from utils.database.model.broker_withdraw import ModelBrokerWithDraw
from utils.logging.log_decorator import INFO
from utils.database.redis_control import RedisHandler
from utils.context_function.time import TimeUtils


@allure.epic("APP")
@allure.feature("返佣")
@allure.severity("blocker")
class TestRebate:
    _mt = ModelTrade()
    _mbr = ModelBrokerRebate()
    _mb = ModelBroker()
    _br = BrokerReport()
    _mbs = ModelSpot()
    _muc = ModelUserCenter()
    _mbw = ModelBrokerWithDraw()
    r = RedisHandler()

    base_url = 'http://192.168.10.215:51035'
    headers = {'Content-Type': 'application/json'}

    user_id = None
    order_list = list()
    # 确定返佣系统，是代理商还是常规返佣
    rebate_system = None
    # 获取当前时间 年-月-日
    current_time = TimeUtils().get_current_datetime('D') + ' 00:00:00'
    # 报表
    upper_day = None
    upper_all = None
    lower_day = None
    lower_all = None
    # 返佣累计
    upper_profit = Decimal('0.0')
    lower_profit = Decimal('0.0')

    @classmethod
    def setup_class(cls):
        # 这是交易者的ID ,即下级
        cls.lower_user_id = 20221047
        # cls.lower_user_id = 20221044
        # 1，合约；2，现货
        cls.trade_type = 2
        cls.order_id = 334412857093390336

    @allure.story("返佣断言")
    def test_rebate(self):
        """
        只用把买卖的类型都测，单次只测一方，也就是两个类型的消息
        step: 获取交易数据
        step: 确定是代理商系统还是常规系统返佣
        step: 获取用户代理系统和常规返佣的资产
        step: 获取用户邀请码比例
        step: 判断上级是否开启合约交易
        step: 确定返佣返现金额，断言用户资产
        todo 没有断言累计收益
        step: 因为现价会发生变化断言报表需要人工肉眼判断，允许存在一点点误差
        :return:
        """
        # 获取订单信息
        if self.trade_type == 2:
            TestRebate.order_list = self._mt.get_spot_order_record(self.lower_user_id, self.order_id)
        else:
            TestRebate.order_list = self._mt.get_swap_front_order_record(self.lower_user_id, self.order_id)
        # 获取交易对
        symbol = self.order_list[0]['symbol']
        # 获取邀请关系
        invite_log = self._mb.get_user_invitation_record_invitee(self.lower_user_id)
        if not invite_log[0]['status']:
            # invitation_id = invite_log[0]['invitation_id']
            raise ValueError('该用户被系统关闭了返佣开关）')
        elif len(invite_log) == 1:
            # 邀請碼ID
            invitation_id = invite_log[0]['invitation_id']
            # 返佣系統 1 常规，2 代理商
            if invite_log[0]['channel_id'] == 0 or invite_log[0]['channel_id'] is None:
                TestRebate.rebate_system = 1
            else:
                TestRebate.rebate_system = 2
        else:
            raise ValueError('同一个用户存在多个邀请人（上级）')

        # 获取邀请码比例
        invite_info = self._mb.get_user_invitation_id(invitation_id)
        # 上级用户ID
        upper_user_id = invite_info[0]['user_id']

        if self.trade_type == 1:
            upper_ratio = invite_info[0]['swap_inviter_ratio']
            lower_ratio = invite_info[0]['swap_invitee_ratio']
        else:
            upper_ratio = invite_info[0]['spot_inviter_ratio']
            lower_ratio = invite_info[0]['spot_invitee_ratio']

        broker_info = self._mb.get_broker(upper_user_id)
        if len(broker_info) == 1:
            # 是代理商，判断下代理商的状态
            if broker_info[0]['status'] == 0:
                pass
                # todo 判断

        # 获取上级的合约开关 (暂时不用)
        # is_swap_opened = bool(self._muc.get_user_info(upper_user_id)[0]['is_swap_opened'])

        # 获取报表信息
        report_info = self.get_report(invitation_id, upper_user_id, self.lower_user_id)
        TestRebate.upper_day = report_info[0]
        TestRebate.upper_all = report_info[1]
        TestRebate.lower_day = report_info[2]
        TestRebate.lower_all = report_info[3]

        # 获取返佣累计信息
        profit_info = self.get_profit(upper_user_id, self.lower_user_id)
        TestRebate.upper_profit = profit_info[0]
        TestRebate.lower_profit = profit_info[1]

        # 计算最终操作对应币种的值
        calculate_result = self.calculate(self.order_list, upper_ratio, lower_ratio)

        INFO.logger.warning(f"当前返佣系统（1：常规   2：代理商）：{self.rebate_system}")
        if self.rebate_system == 1:
            # 常规返佣系统
            # 获取用户资产
            upper_account = self._mbr.get_normal_user_assets_symbol(symbol, upper_user_id, 1, self.trade_type)
            lower_account = self._mbr.get_normal_user_assets_symbol(symbol, self.lower_user_id, 2, self.trade_type)
            # 執行隊列
            self.send_mq()
            # 断言上级资产
            upper_execute_data = calculate_result[0]
            self.assert_account(upper_user_id, 1, upper_account, upper_execute_data)
            # 断言下级资产
            lower_execute_data = calculate_result[1]
            self.assert_account(self.lower_user_id, 2, lower_account, lower_execute_data)

        else:
            # 代理商返佣系统
            # 获取用户资产
            upper_account = self._mbr.get_user_assets_symbol(symbol, upper_user_id, 1, self.trade_type)
            lower_account = self._mbr.get_user_assets_symbol(symbol, self.lower_user_id, 2, self.trade_type)
            # 執行隊列
            self.send_mq()
            # 断言上级资产
            upper_execute_data = calculate_result[0]
            self.assert_account(upper_user_id, 1, upper_account, upper_execute_data)
            # 断言下级资产
            lower_execute_data = calculate_result[1]
            self.assert_account(self.lower_user_id, 2, lower_account, lower_execute_data)

        # 预期报表数据
        assert_report_info = self.get_report(invitation_id, upper_user_id, self.lower_user_id)

        # 需要人工排查，因为大家使用的折U的现价可能存在误差影响测试
        INFO.logger.warning('需要人工排查，因为大家使用的折U的现价可能存在误差影响测试，count 没有实现断言')
        INFO.logger.error(f"{self.upper_day}")
        INFO.logger.error(f"{assert_report_info[0]}")
        INFO.logger.warning('----')
        INFO.logger.error(f"{self.upper_all}")
        INFO.logger.error(f"{assert_report_info[1]}")
        INFO.logger.warning('----')
        INFO.logger.error(f"{self.lower_day}")
        INFO.logger.error(f"{assert_report_info[2]}")
        INFO.logger.warning('----')
        INFO.logger.error(f"{self.lower_all}")
        INFO.logger.error(f"{assert_report_info[3]}")

        # 累积佣金预期数据
        INFO.logger.warning('----累积佣金预期数据')
        assert_profit_info = self.get_profit(upper_user_id, self.lower_user_id)
        INFO.logger.error(f"{self.upper_profit}")
        INFO.logger.error(f"{assert_profit_info[0]}")
        INFO.logger.warning('----')
        INFO.logger.error(f"{self.lower_profit}")
        INFO.logger.error(f"{assert_profit_info[1]}")

    def assert_account(self, user_id, user_type, original_data: dict, operating_amount):
        """
        断言资产，（通用）
        :param user_id:
        :param user_type:
        :param original_data:
        :param operating_amount:
        :return:
        """
        INFO.logger.warning(original_data)
        INFO.logger.warning(operating_amount)
        # 返佣系統 1 常规，2 代理商

        if self.rebate_system == 1:
            for currency, account in original_data.items():
                if operating_amount.__contains__(currency):
                    rebate_amount = operating_amount[currency]
                    pending = account['pending'] + rebate_amount
                    settled = account['settled']
                    withdrawal = account['withdrawal']
                    total = account['total'] + rebate_amount
                    assert self._mbw.assert_normal_user_assets(user_id, user_type, self.trade_type, currency, pending,
                                                               settled, withdrawal, total)
                else:
                    # 暂时不判零
                    pass
        else:
            for currency, account in original_data.items():
                if operating_amount.__contains__(currency):
                    rebate_amount = operating_amount[currency]
                    pending = account['pending'] + rebate_amount
                    settled = account['settled']
                    withdrawal = account['withdrawal']
                    total = account['total'] + rebate_amount
                    assert self._mbw.assert_user_assets(user_id, user_type, self.trade_type, currency, pending,
                                                        settled, withdrawal, total)
                else:
                    # 暂时不判零
                    pass

    @staticmethod
    def zero_data(account) -> dict:
        """
        获取操作金额为 0 的数据集
        :param account:
        :return:
        """
        zero_account = dict()
        for currency, account in account.items():
            zero_account[currency] = Decimal('0.0')
        return zero_account

    def calculate(self, order_list: list, upper_ratio, lower_ratio):
        """
        获取每个币种最终的操作金额
        :param order_list:
        :param upper_ratio:
        :param lower_ratio:
        :return:
        """
        upper_execute_data = dict()
        lower_execute_data = dict()
        for order in order_list:
            # 计算佣金
            upper_money = order['fee'] * upper_ratio * -1 / 100
            if dict(upper_execute_data).__contains__(order['fee_currency']):
                upper_money = upper_money + upper_execute_data[order['fee_currency']]
            upper_execute_data[order['fee_currency']] = upper_money

            lower_money = order['fee'] * lower_ratio * -1 / 100
            if dict(lower_execute_data).__contains__(order['fee_currency']):
                lower_money = lower_money + lower_execute_data[order['fee_currency']]
            lower_execute_data[order['fee_currency']] = lower_money

            # 计算手续费 fee
            if order['fee_currency'] != 'usdt':
                # 去 redis 拿当前现价
                coin_price = eval(self.r.get_hget('spot:new:price', order['fee_currency'] + '_usdt'))['price']
                fee_amount = order['fee'] * Decimal(str(coin_price))
            else:
                fee_amount = order['fee']
            TestRebate.upper_day['fee'] = self.upper_day['fee'] + fee_amount * -1
            TestRebate.upper_all['fee'] = self.upper_all['fee'] + fee_amount * -1
            TestRebate.lower_day['fee'] = self.lower_day['fee'] + fee_amount * -1
            TestRebate.lower_all['fee'] = self.lower_all['fee'] + fee_amount * -1

            # 计算佣金
            TestRebate.upper_day['rebate'] = self.upper_day['rebate'] + fee_amount * upper_ratio * -1 / 100
            TestRebate.upper_all['rebate'] = self.upper_all['rebate'] + fee_amount * upper_ratio * -1 / 100
            TestRebate.lower_day['rebate'] = self.lower_day['rebate'] + fee_amount * lower_ratio * -1 / 100
            TestRebate.lower_all['rebate'] = self.lower_all['rebate'] + fee_amount * lower_ratio * -1 / 100

            # 添加佣金累计
            TestRebate.upper_profit = self.upper_profit + fee_amount * upper_ratio * -1 / 100
            TestRebate.lower_profit = self.lower_profit + fee_amount * lower_ratio * -1 / 100

            # 计算交易额
            if self.trade_type == 1:
                # 合约
                size = self._mt.get_swap_front_config(order['symbol'])
                TestRebate.upper_day['deal_amount'] = self.upper_day['deal_amount'] + size * order['trade_volume']
                TestRebate.upper_all['deal_amount'] = self.upper_all['deal_amount'] + size * order['trade_volume']
                TestRebate.lower_day['deal_amount'] = self.lower_day['deal_amount'] + size * order['trade_volume']
                TestRebate.lower_all['deal_amount'] = self.lower_all['deal_amount'] + size * order['trade_volume']
            else:
                # 现货
                if order['fee_currency'] != 'usdt':
                    # 去 redis 拿当前现价
                    coin_price = eval(self.r.get_hget('spot:new:price', order['fee_currency'] + '_usdt'))['price']
                    transaction_amount = order['total'] * Decimal(str(coin_price))
                else:
                    # USDT 直接累计
                    transaction_amount = order['trade_number']
                TestRebate.upper_day['deal_amount'] = self.upper_day['deal_amount'] + transaction_amount
                TestRebate.upper_all['deal_amount'] = self.upper_day['deal_amount'] + transaction_amount
                TestRebate.lower_day['deal_amount'] = self.upper_day['deal_amount'] + transaction_amount
                TestRebate.lower_all['deal_amount'] = self.upper_day['deal_amount'] + transaction_amount

        return upper_execute_data, lower_execute_data

    def send_mq(self):
        """
        模拟队列发送请求
        :return:
        """
        data = list()
        if self.trade_type == 1:
            for item in self.order_list:
                one = dict()
                one['id'] = item['id']
                one['userId'] = item['user_id']
                one['orderId'] = item['order_id']
                one['orderOppositeId'] = item['order_opposite_id']
                one['symbol'] = item['symbol']
                # 成交记录类型: 1=买单 2=卖单
                one['tradeType'] = item['trade_type']
                one['tradePrice'] = str(item['trade_price'])
                one['tradeVolume'] = str(item['trade_volume'])
                one['profit'] = str(item['profit'])
                one['fee'] = str(item['fee'])
                one['feeCurrency'] = item['fee_currency']
                # 流动性方向,1:taker;2:maker
                one['role'] = item['role']
                data.append(one)
            # 发送请求
            INFO.logger.warning(data)
            result = post(url=self.base_url + '/v3/public/mq-order-test', data=dumps(data), headers=self.headers)
            INFO.logger.warning(result.json())

        else:
            for item in self.order_list:
                one = dict()
                one['id'] = item['id']
                one['userId'] = item['user_id']
                one['orderId'] = item['order_id']
                one['orderOppositeId'] = item['order_opposite_id']
                one['symbol'] = item['symbol']
                one['tradeType'] = item['trade_type']
                one['tradeNumber'] = str(item['trade_number'])
                one['price'] = str(item['price'])
                one['total'] = str(item['total'])
                one['totalCurrency'] = item['total_currency']
                one['fee'] = str(item['fee'])
                one['feeCurrency'] = item['fee_currency']
                one['role'] = item['role']
                data.append(one)
            # 发送请求
            INFO.logger.warning(data)
            result = post(url=self.base_url + '/v3/public/spot-mq-order-test', data=dumps(data), headers=self.headers)
            INFO.logger.warning(result.json())

        # 等待队列相应
        sleep(5)

    def get_report(self, invitation_id, upper_user_id, lower_user_id):
        """
        获取上下级的报表情况
        """
        _br = BrokerReport()
        if self.rebate_system == 1:
            if self.trade_type == 1:
                # 合约
                upper_day = _br.get_normal_swap_reports_inviter_day(invitation_id, upper_user_id, self.current_time)
                upper_all = _br.get_normal_swap_reports_inviter_all(invitation_id, upper_user_id)
                lower_day = _br.get_normal_swap_reports_invitee_day(invitation_id, lower_user_id, self.current_time)
                lower_all = _br.get_normal_swap_reports_invitee_all(invitation_id, lower_user_id)
            else:
                # 现货
                upper_day = _br.get_normal_spot_reports_inviter_day(invitation_id, upper_user_id, self.current_time)
                upper_all = _br.get_normal_spot_reports_inviter_all(invitation_id, upper_user_id)
                lower_day = _br.get_normal_spot_reports_invitee_day(invitation_id, lower_user_id, self.current_time)
                lower_all = _br.get_normal_spot_reports_invitee_all(invitation_id, lower_user_id)
        else:
            if self.trade_type == 1:
                # 合约
                upper_day = _br.get_swap_reports_broker_day(invitation_id, upper_user_id, self.current_time)
                upper_all = _br.get_swap_reports_broker_all(invitation_id, upper_user_id)
                lower_day = _br.get_swap_reports_user_day(invitation_id, lower_user_id, self.current_time)
                lower_all = _br.get_swap_reports_user_all(invitation_id, lower_user_id)
            else:
                # 现货
                upper_day = _br.get_spot_reports_broker_day(invitation_id, upper_user_id, self.current_time)
                upper_all = _br.get_spot_reports_broker_all(invitation_id, upper_user_id)
                lower_day = _br.get_spot_reports_user_day(invitation_id, lower_user_id, self.current_time)
                lower_all = _br.get_spot_reports_user_all(invitation_id, lower_user_id)
        return upper_day, upper_all, lower_day, lower_all

    def get_profit(self, upper_user_id, lower_user_id):
        """
        获取累计数据
        :return:
        """
        if self.trade_type == 1:
            upper_profit = self._mb.get_user_invitation_profit(upper_user_id, lower_user_id, 1)
            lower_profit = self._mb.get_user_invitation_profit(upper_user_id, lower_user_id, 2)
        else:
            upper_profit = self._mb.get_user_invitation_profit(upper_user_id, lower_user_id, 3)
            lower_profit = self._mb.get_user_invitation_profit(upper_user_id, lower_user_id, 4)
        return upper_profit, lower_profit


if __name__ == '__main__':
    pytest.main([
        'test_v3_product_purchase.py',
        '-s',
        '-W',
        'ignore:Module already imported:pytest.PytestWarning'
    ])
