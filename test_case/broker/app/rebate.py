# _*_ coding: utf-8 _*_
# Time:     2023/10/12 9:41
# Author:   Otter.Lin
# Describe:
from decimal import Decimal

import allure

from utils.database.model.spot import ModelSpot
from utils.database.model.trade import ModelTrade
from utils.database.model.broker_rebate import ModelBrokerRebate
from utils.database.model.broker import ModelBroker
from utils.database.model.user_center import ModelUserCenter
from utils.database.model.broker_withdraw import ModelBrokerWithDraw

from utils.logging.log_decorator import INFO


@allure.epic("APP")
@allure.feature("返佣")
@allure.severity("blocker")
class TestRebate:
    _mt = ModelTrade()
    _mbr = ModelBrokerRebate()
    _mb = ModelBroker()
    _mbs = ModelSpot()
    _muc = ModelUserCenter()
    _mbw = ModelBrokerWithDraw()

    user_id = None
    order_list = list()
    rebate_system = None

    @classmethod
    def setup_class(cls):
        # 这是交易者的ID ,即下级
        cls.lower_user_id = 20220997
        # 1，合约；2，现货
        cls.trade_type = 2
        cls.order_id = 332188213397422080

    def setup_method(self):
        pass

    @allure.story("现货返佣断言")
    def test_rebate(self):
        """
        只用把买卖的类型都测，单次只测一方，也就是两个类型的消息
        step: 获取交易数据
        step: 确定是代理商系统还是常规系统返佣
        step: 获取用户代理系统和常规返佣的资产
        step: 获取用户邀请码比例
        step: 判断上级是否开启合约交易
        :return:
        """
        # 获取订单信息
        TestRebate.order_list = self._mt.get_spot_order_record(self.lower_user_id, self.order_id)
        # 获取交易对
        symbol = self.order_list[0]['symbol']
        # 获取邀请关系
        invite_log = self._mb.get_user_invitation_record_invitee(self.lower_user_id)
        if len(invite_log) == 0:
            raise ValueError('该用户没有上级')
        elif len(invite_log) == 1:
            # 邀請碼ID
            invitation_id = invite_log[0]['invitation_id']
            # 返佣系統 1 常规，2 代理商
            if bool(invite_log[0]['channel_id']):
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

        # 获取上级的合约开关
        is_swap_opened = bool(self._muc.get_user_info(upper_user_id)[0]['is_swap_opened'])

        if self.rebate_system == 1:
            # 代理商系统
            upper_account = self._mbr.get_normal_user_assets_symbol(symbol, self.lower_user_id, 1, self.trade_type)
            lower_account = self._mbr.get_normal_user_assets_symbol(symbol, self.lower_user_id, 2, self.trade_type)

            if is_swap_opened:
                # 开
                for order in self.order_list:
                    print(order)
            else:
                # 关
                zero_data = self.zero_data(upper_account)
                # 这边只断言一个资产不断言其他东西
                self.assert_account(upper_user_id, 1, upper_account, zero_data)

        else:

            # 常规返佣系统
            upper_account = self._mbr.get_user_assets_symbol(symbol, self.lower_user_id, 1, self.trade_type)
            lower_account = self._mbr.get_user_assets_symbol(symbol, self.lower_user_id, 2, self.trade_type)

            if is_swap_opened:
                # 开
                calculate_result = self.calculate(self.order_list, upper_ratio, lower_ratio)
                upper_execute_data = calculate_result[0]
                lower_execute_data = calculate_result[1]
                self.assert_account(upper_user_id, 1, upper_account, upper_execute_data)
                self.assert_account(lower_account, 2, lower_account, lower_execute_data)
            else:
                # 关
                zero_data = self.zero_data(upper_account)
                # 这边只断言一个资产不断言其他东西
                self.assert_account(upper_user_id, 1, upper_account, zero_data)

    def assert_account(self, user_id, user_type, original_data: dict, operating_amount):
        """
        断言资产
        :param user_id:
        :param user_type:
        :param original_data:
        :param operating_amount:
        :return:
        """
        # 返佣系統 1 常规，2 代理商
        if self.rebate_system == 1:
            for currency, account in original_data.items():
                pending = account['pending'] + operating_amount['currency']['pending']
                settled = account['settled']
                withdrawal = account['pending']
                total = account['total'] + operating_amount['currency']['total']
                assert self._mbw.assert_user_assets(user_id, user_type, self.trade_type, currency, pending, settled,
                                                    withdrawal, total)
        else:
            for currency, account in original_data.items():
                pending = account['pending'] + operating_amount['currency']['pending']
                settled = account['settled']
                withdrawal = account['pending']
                total = account['total'] + operating_amount['currency']['total']
                assert self._mbw.assert_normal_user_assets(user_id, user_type, self.trade_type, currency, pending,
                                                           settled, withdrawal, total)

    @staticmethod
    def zero_data(account) -> dict:
        """
        获取操作金额为 0 的数据集
        :param account:
        :return:
        """
        zero_account = dict()
        for currency, account in account.items():
            t = dict()
            t['pending'] = Decimal('0.0')
            t['settled'] = Decimal('0.0')
            t['withdrawal'] = Decimal('0.0')
            t['total'] = Decimal('0.0')
            zero_account[currency] = t
        return zero_account

    @staticmethod
    def calculate(order_list: list, upper_ratio, lower_ratio):
        """
        :param order_list:
        :param upper_ratio:
        :param lower_ratio:
        :return:
        """
        upper_execute_data = dict()
        lower_execute_data = dict()
        for order in order_list:
            if dict(upper_execute_data).__contains__('currency'):
                upper_money = order['fee'] * upper_ratio + upper_execute_data[order['currency']]
            else:
                upper_money = order['fee'] * upper_ratio
            upper_execute_data[order['fee_currency']] = upper_money

            if dict(upper_execute_data).__contains__('currency'):
                lower_money = order['fee'] * lower_ratio + lower_execute_data[order['currency']]
            else:
                lower_money = order['fee'] * lower_ratio
            lower_execute_data[order['fee_currency']] = lower_money

        return upper_execute_data, lower_execute_data


if __name__ == '__main__':
    pass
