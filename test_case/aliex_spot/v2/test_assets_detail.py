# _*_ coding: utf-8 _*_
# Time:     2024/1/15 17:02
# Author:   Otter.Lin
# Describe:
import allure

from test_case.aliex_spot.account_utils import *
from utils.context_function.calculate import round_
from utils.database.mongo_control import MongoDB


@allure.epic("现货")
@allure.feature("每日资产备份")
@allure.severity("normal")
class TestAssetsDetailV2:
    # TODO 验证的 UID
    user_id = 20222029
    # user_id = 20220109
    # user_id = 20220113
    # 今天的 UTC时间
    today_utc = TimeUtils().calculate_time(
        TimeUtils().calculate_time(time_format='D', time_type='datetime'),
        time_type='datetime',
        hours=-8
    )
    r = MongoDB('superex', 'user_assets_detail')

    @allure.story('现货')
    def test_assets_detail_spot(self):
        spot_list = get_spot_amount(self.user_id, is_account=False)

        for key, value in spot_list.items():
            mongo = self.r.find_one(
                {'user_id': self.user_id, 'currency': key, 'create_time': self.today_utc, 'type': 1}
            )
            INFO.logger.warning(f'【1】当前断言币种:{key}')
            if value['usdt'] == 0:
                continue
            self.assert_data(value, mongo)

    @allure.story('合约')
    def test_assets_detail_swap(self):
        swap_list = get_swap_amount(self.user_id, is_account=False)
        for key, value in swap_list.items():
            mongo = self.r.find_one(
                {'user_id': self.user_id, 'currency': key, 'create_time': self.today_utc, 'type': 2}
            )
            INFO.logger.warning(f'【2】当前断言币种:{key}')
            self.assert_data(value, mongo)

    @allure.story('合约盈亏')
    def test_assets_detail_swap_er(self):
        swap_earnings_list = get_swap_position_amount_list(self.user_id)
        for key, value in swap_earnings_list.items():
            mongo = self.r.find_one(
                {'user_id': self.user_id, 'currency': key, 'create_time': self.today_utc, 'type': 3}
            )
            INFO.logger.warning(f'【3】当前断言币种:{key}')
            self.assert_data(value, mongo)

    @allure.story('P2P')
    def test_assets_detail_p2p(self):
        # P2P资产
        p2p_list = get_p2p_amount(self.user_id, is_account=False)
        for key, value in p2p_list.items():
            mongo = self.r.find_one(
                {'user_id': self.user_id, 'currency': key, 'create_time': self.today_utc, 'type': 4}
            )
            INFO.logger.warning(f'【4】当前断言币种:{key}')
            self.assert_data(value, mongo)

    @allure.story('理财利息')
    def test_assets_detail_finance_account(self):
        # 理财-利息资产
        finance_interest_list = get_finance_amount(self.user_id, is_account=False)
        for key, value in finance_interest_list.items():
            mongo = self.r.find_one(
                {'user_id': self.user_id, 'currency': key, 'create_time': self.today_utc, 'type': 5}
            )
            INFO.logger.warning(f'【5】当前断言币种:{key}')
            self.assert_data(value, mongo)

    @allure.story('理财持仓')
    def test_assets_detail_finance_deposit(self):
        finance_deposit_list = get_finance_deposit_amount(self.user_id, is_account=False)
        for key, value in finance_deposit_list.items():
            mongo = self.r.find_one(
                {'user_id': self.user_id, 'currency': key, 'create_time': self.today_utc, 'type': 6}
            )
            INFO.logger.warning(f'【6】当前断言币种:{key}')
            self.assert_data(value, mongo)

    @allure.story('ET')
    def test_assets_detail_et(self):
        et_rewards_list = get_et_rewards_amount(self.user_id, is_account=False)
        for key, value in et_rewards_list.items():
            mongo = self.r.find_one(
                {'user_id': self.user_id, 'currency': key, 'create_time': self.today_utc, 'type': 7}
            )

            INFO.logger.warning(f'【7】当前断言币种:{key}')
            if value['usdt'] == 0:
                continue
            self.assert_data(value, mongo)

    @allure.story('scs')
    def test_assets_detail_scs(self):
        # Scs奖励资产
        scs_list = get_scs_amount(self.user_id, is_account=False)
        for key, value in scs_list.items():
            mongo = self.r.find_one(
                {'user_id': self.user_id, 'currency': key, 'create_time': self.today_utc, 'type': 8}
            )
            INFO.logger.warning(f'【8】当前断言币种:{key}')
            if value['usdt'] == 0:
                continue
            self.assert_data(value, mongo)

    @allure.story('free_spot')
    def test_assets_detail_free_spot(self):
        free_list = get_free_spot_amount(self.user_id, is_account=False)
        for key, value in free_list.items():
            mongo = self.r.find_one(
                {'user_id': self.user_id, 'currency': key, 'create_time': self.today_utc, 'type': 9}
            )
            INFO.logger.warning(f'【9】当前断言币种:{key}')
            if value['usdt'] == 0:
                continue
            self.assert_data(value, mongo)

    @staticmethod
    def assert_data(value, mongo):
        INFO.logger.error(f"PY:{value['amount']}  *  {value['usdt']}  *  {value['btc']}")
        if mongo:
            INFO.logger.error(f"MG:{mongo['amount']}  *  {mongo['amount_usdt']}  *  {mongo['amount_btc']}")
            assert round_(Decimal(mongo['amount']), 15, 1) == round_(value['amount'], 15, 1)
            assert round_(Decimal(mongo['amount_usdt']), 6, 1) == round_(value['usdt'], 6, 1)
            assert round_(Decimal(mongo['amount_btc']), 6, 1) == round_(value['btc'], 6, 1)
        else:

            INFO.logger.error(f"未发现断言数据")
            raise AssertionError('没有发现断言数据')

    def setup(self):
        INFO.logger.info('')
        INFO.logger.info('*' * 20 + 'start' + '*' * 20)

    def teardown(self):
        INFO.logger.info('*' * 20 + 'end' + '*' * 20)


if __name__ == '__main__':
    pass
