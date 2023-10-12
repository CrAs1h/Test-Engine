# _*_ coding: utf-8 _*_
# Time:     2023/10/12 9:41
# Author:   Otter.Lin
# Describe:
from decimal import Decimal

import allure

from utils.database.model.spot import ModelSpot
from utils.database.model.broker_withdraw import ModelBrokerWithDrawInit, ModelBrokerWithDraw
from utils.database.model.broker import ModelBroker
from utils.logging.log_decorator import INFO


@allure.epic("APP")
@allure.feature("提现")
@allure.severity("blocker")
class TestWithdraw:
    _mbwi = ModelBrokerWithDrawInit()
    _mbw = ModelBrokerWithDraw()
    _mb = ModelBroker()
    _mbs = ModelSpot()
    _user_id = None
    # 用户现货资产存根
    _spot_account_list = dict()
    # 用户资产，用于存根, up 上级，即usertype=1
    _normal_up_account = list()
    _normal_down_account = list()
    _broker_up_account = list()
    _broker_down_account = list()
    _account_list = dict()

    @classmethod
    def setup_class(cls):
        cls._user_id = 20220958
        # 1，合约；2，现货
        cls._withdraw_type = 2

    def setup_method(self):
        self._mbwi.init_user_assets(self._user_id, '1')
        self._mbwi.init_normal_user_assets(self._user_id, '1.1')

    @allure.story("提現斷言")
    def test_withdraw(self):
        """
        step1: 获取用户当前资产存根，把代理商的资产和常规的资产分寸，后续再合并
        step2: 执行提现
        step3: 断言数据，代理商资产，代理商资产LOG，现货资产增加
        提现会把所有的 settle 清零， 增加到 withdraw
        如果出现相同的币种，提现记录会合并
        :return:
        """
        """
        STEP1 数据存根
        """
        self.process_account(1, 1, self._mb.get_normal_user_assets(self._user_id, 1, self._withdraw_type))
        self.process_account(1, 2, self._mb.get_normal_user_assets(self._user_id, 2, self._withdraw_type))
        self.process_account(2, 1, self._mb.get_user_assets(self._user_id, 1, self._withdraw_type))
        self.process_account(2, 2, self._mb.get_user_assets(self._user_id, 2, self._withdraw_type))

        # 何必所有账户资产
        self.merge_account()

        self.process_spot_account()
        INFO.logger.warning(f'现货数据：{self._spot_account_list}')

        """
        STEP2 执行提现
        """

        # todo 执行提现操作
        """
        STEP3 分个断言【返佣系统】资产
        """

        # # 代理商表的上级断言
        # for _account in self._broker_up_account:
        #     withdraw_sum = _account['withdrawal'] + _account['settled']
        #     _t = self._mbw.assert_user_assets(self._user_id, 1, self._withdraw_type, _account['currency'],
        #                                       _account['pending'], 0, withdraw_sum, _account['total'])
        #     assert _t
        # # 代理商表的下级断言
        # for _account in self._broker_down_account:
        #     withdraw_sum = _account['withdrawal'] + _account['settled']
        #     _t = self._mbw.assert_user_assets(self._user_id, 2, self._withdraw_type, _account['currency'],
        #                                       _account['pending'], 0, withdraw_sum, _account['total'])
        #     assert _t
        # # 查柜表的上级断言
        # for _account in self._normal_up_account:
        #     withdraw_sum = _account['withdrawal'] + _account['settled']
        #     _t = self._mbw.assert_normal_user_assets(self._user_id, 1, self._withdraw_type, _account['currency'],
        #                                              _account['pending'], 0, withdraw_sum, _account['total'])
        #     assert _t
        # # 常规表的下级断言
        # for _account in self._normal_down_account:
        #     withdraw_sum = _account['withdrawal'] + _account['settled']
        #     _t = self._mbw.assert_normal_user_assets(self._user_id, 2, self._withdraw_type, _account['currency'],
        #                                              _account['pending'], 0, withdraw_sum, _account['total'])
        #     assert _t

        # todo 让开发确定下 user_type rebate_type 用法
        # todo 折 U 也可以弄了
        for key, value in self._account_list.items():
            # 断言 代理商的资产LOG
            assert self._mbw.assert_user_money_log(self._user_id, key, value['settled'],
                                                   self._withdraw_type, 1, 3)

            # 断言现货的资产
            available = self._spot_account_list[key]['available'] + value['settled']
            assert self._mbs.assert_spot_user_assets(self._user_id, key, available, value['frozen'])

    @staticmethod
    def process_account(system_type, user_type, sql_result_account_list):
        """
        :param system_type 1 常规返佣系统   2：代理商返佣系统
        :param user_type: 1 上级， 2 下级
        :param sql_result_account_list: sql查询返回的资产结果
        :return: 处理后的结果 list
        """
        account_list = list()
        for account_item in sql_result_account_list:
            account = dict()
            account['currency'] = account_item['currency']
            account['pending'] = account_item['pending']
            account['settled'] = account_item['settled']
            account['withdrawal'] = account_item['withdrawal']
            account['total'] = account_item['total']
            account_list.append(account)
        # 判断类型存根
        if system_type == 1:
            if user_type == 1:
                TestWithdraw._normal_up_account = account_list
            elif user_type == 2:
                TestWithdraw._normal_down_account = account_list
        elif system_type == 2:
            if user_type == 1:
                TestWithdraw._broker_up_account = account_list
            elif user_type == 2:
                TestWithdraw._broker_down_account = account_list

    def merge_account(self):
        """
        合并所有资产
        :return:
        """
        account_list = dict()
        # 合并常规上级
        for item in self._normal_up_account:
            _t = dict()
            _t['settled'] = item['settled']
            account_list[item['currency']] = _t
        # 合并常規下級
        for item in self._normal_down_account:
            _t = dict()
            if account_list.__contains__(item['currency']):
                settled = account_list[item['currency']]['settled'] + item['settled']
                _t['settled'] = settled
            else:
                _t['settled'] = item['settled']
            account_list[item['currency']] = _t
        # 合并代理商系统上级
        for item in self._broker_up_account:
            _t = dict()
            if account_list.__contains__(item['currency']):
                settled = account_list[item['currency']]['settled'] + item['settled']
                _t['settled'] = settled
            else:
                _t['settled'] = item['settled']
            account_list[item['currency']] = _t
        # 合并代理商系统下级
        for item in self._broker_down_account:
            _t = dict()
            if account_list.__contains__(item['currency']):
                settled = account_list[item['currency']]['settled'] + item['settled']
                _t['settled'] = settled
            else:
                _t['settled'] = item['settled']
            account_list[item['currency']] = _t

        INFO.logger.info(account_list)
        TestWithdraw._account_list = account_list

    def process_spot_account(self):
        spot_account = dict()
        for item in self._mbs.get_spot_user_assets(self._user_id):
            t = dict()
            t['available'] = item['available']
            t['frozen'] = item['frozen']
            spot_account[item['currency']] = t
        TestWithdraw._spot_account_list = spot_account

        # 处理需要提现时，用户没有这个账户的资产数据的问题
        for key, value in self._account_list.items():
            t = dict()
            t['available'] = Decimal('0.00')
            t['frozen'] = Decimal('0.00')
            if not self._spot_account_list.__contains__(key):
                TestWithdraw._spot_account_list[key] = t
