# _*_ coding: utf-8 _*_
# Time:     2023/11/30 17:02
# Author:   Otter.Lin
# Describe:
from decimal import Decimal

import allure
from requests import get

from model.superex_trade import SuperexTrade
from model.superex_otc import SuperexOtc
from model.superex_activity import SuperexActivity
from model.superex_finance import SuperexFinance
from model.superex_resource import SuperexResource

from utils.logging.log_decorator import INFO
from utils.context_function.calculate import Calculate
from utils.context_function.time import TimeUtils
from utils.database.mongo_control import MongoDB


@allure.epic("现货")
@allure.feature("每日资产10分钟趋势")
@allure.severity("normal")
class TestSpotAsset:
    base_url = 'http://swap.test.svc.cluster.local'
    # TODO 更换集合名称
    mongo_db = MongoDB('superex', 'assets_statistics_day')

    @allure.story("现货资产快照")
    def test_spot_backups(self):
        user_id = 20221043
        # 现货
        spot_usdt_amount, spot_btc_amount = self.get_spot_amount(user_id)
        # 合约
        swap_usdt_amount, swap_btc_amount = self.get_swap_amount(user_id)
        # 合约未实现盈亏
        swap_earnings_usdt_amount, swap_earnings_btc_amount = self.get_swap_position_amount(user_id)
        # P2P资产
        p2p_usdt_amount, p2p_btc_amount = self.get_p2p_amount(user_id)
        # 理财-利息资产
        finance_interest_usdt_amount, finance_interest_btc_amount = self.get_finance_amount(user_id)
        # 理财-持仓资产
        finance_deposit_usdt_amount, finance_deposit_btc_amount = self.get_finance_deposit_amount(user_id)
        # ET奖励资产 涵活动赠送的SCS
        et_rewards_usdt_amount, et_rewards_btc_amount = self.get_et_rewards_amount(user_id)
        # Scs奖励资产
        scs_usdt_amount, scs_btc_amount = self.get_scs_amount(user_id)

        usdt_total = (spot_usdt_amount + swap_usdt_amount + swap_earnings_usdt_amount + p2p_usdt_amount +
                      finance_deposit_usdt_amount + finance_interest_usdt_amount + et_rewards_usdt_amount +
                      scs_usdt_amount)
        btc_total = (spot_btc_amount + swap_btc_amount + swap_earnings_btc_amount + p2p_btc_amount +
                     finance_deposit_btc_amount + finance_interest_btc_amount + et_rewards_btc_amount + scs_btc_amount)

        INFO.logger.error(f"【USDT】{usdt_total}")
        INFO.logger.error(f"【btc】{btc_total}")

        # 获取当前时间段
        INFO.logger.warning(f"{TimeUtils().get_current_datetime('s')}")
        # 通过user_id 获取用户信息
        mongo_data = self.mongo_db.find_and_sort({"userId": user_id}, ('window_start', -1))

        INFO.logger.error(f"以下为MongoDB查询结果  {mongo_data[0]['window_start']}")
        INFO.logger.error(f"【USDT】   {mongo_data[0]['usdtPrice']}")
        INFO.logger.error(f"【btc】   {mongo_data[0]['btcAmount']}")

    @staticmethod
    def get_spot_amount(user_id):
        """
        获取现货的资产总值
        :param user_id:
        :return:
        """
        # 获取现货当前资产
        spot_account_list = SuperexTrade().spot_user_assets(user_id=user_id)

        # 现货折算
        spot_usdt_amount = Decimal('0.0')
        spot_btc_amount = Decimal('0.0')
        for account in spot_account_list:
            currency = account['currency']
            available = account['available']
            frozen = account['frozen']
            total = available + frozen

            # USDT 价格
            spot_usdt_amount += Calculate().change_usdt_amount(total, currency)
            # BTC 价格
            spot_btc_amount += Calculate().change_btc_amount(total, currency)

        INFO.logger.warning(f'现货 USDT总额：{spot_usdt_amount}')
        INFO.logger.warning(f'现货 BTC总额：{spot_btc_amount}')
        return spot_usdt_amount, spot_btc_amount

    @staticmethod
    def get_swap_amount(user_id):
        """
        获取合约的资产总值
        :param user_id:
        :return:
        """
        # 获取合约当前资产
        account_list = SuperexTrade().swap_front_user_assets(user_id=user_id)
        # 折算
        usdt_amount = Decimal('0.0')
        btc_amount = Decimal('0.0')
        for account in account_list:
            currency = str(account['currency'])
            available = account['available']
            # USDT 价格
            usdt_amount += Calculate().change_usdt_amount(available, currency)
            # BTC 价格
            btc_amount += Calculate().change_btc_amount(available, currency)

        INFO.logger.warning(f'合约 USDT总额：{usdt_amount}')
        INFO.logger.warning(f'合约 BTC总额：{btc_amount}')
        return usdt_amount, btc_amount

    def get_swap_position_amount(self, user_id):
        """
        获取盈亏
        :param user_id:
        :return:
        """
        header = {
            "language": "zh-TC",
            'userId': str(user_id)
        }
        # 获取合约当前资产
        account_list = SuperexTrade().swap_front_position(user_id=user_id)
        # 折算
        usdt_amount = Decimal('0.0')
        btc_amount = Decimal('0.0')
        earnings_result = get(url=self.base_url + f'/swap/position/all', headers=header).json()
        earnings = Decimal(str(earnings_result['data'][0]['profit']))
        # USDT 价格
        usdt_amount += Calculate().change_usdt_amount(earnings, 'usdt')
        # BTC 价格
        btc_amount += Calculate().change_btc_amount(earnings, 'usdt')

        INFO.logger.warning(f'合约 未实现盈亏USDT总额：{usdt_amount}')
        INFO.logger.warning(f'合约 未实现盈亏BTC总额：{btc_amount}')
        return usdt_amount, btc_amount

    @staticmethod
    def get_p2p_amount(user_id):
        # 获取合约当前资产
        account_list = SuperexOtc().otc_user_assets(user_id=user_id)
        # 折算
        usdt_amount = Decimal('0.0')
        btc_amount = Decimal('0.0')
        for account in account_list:
            currency = str(account['currency'])
            available = account['available']
            cash_deposit = account['cash_deposit']
            frozen = account['frozen']
            total = available + cash_deposit + frozen

            # USDT 价格
            usdt_amount += Calculate().change_usdt_amount(total, currency)
            # BTC 价格
            btc_amount += Calculate().change_btc_amount(total, currency)

        INFO.logger.warning(f'P2P USDT总额：{usdt_amount}')
        INFO.logger.warning(f'P2P BTC总额：{btc_amount}')
        return usdt_amount, btc_amount

    @staticmethod
    def get_finance_amount(user_id):
        # 获取当前资产
        account_list = SuperexFinance().account(user_id=user_id)
        # 折算
        usdt_amount = Decimal('0.0')
        btc_amount = Decimal('0.0')
        for account in account_list:
            currency = str(account['currency'])
            balance = account['balance']

            # USDT 价格
            usdt_amount += Calculate().change_usdt_amount(balance, currency)
            # BTC 价格
            btc_amount += Calculate().change_btc_amount(balance, currency)

        INFO.logger.warning(f'理财-利息 USDT总额：{usdt_amount}')
        INFO.logger.warning(f'理财-利息 BTC总额：{btc_amount}')
        return usdt_amount, btc_amount

    @staticmethod
    def get_finance_deposit_amount(user_id):
        # 获取当前资产
        account_list = SuperexFinance().deposit(user_id=user_id, state=1)
        # 折算
        usdt_amount = Decimal('0.0')
        btc_amount = Decimal('0.0')
        for account in account_list:
            currency = str(account['currency'])
            amount = account['amount']
            frozen = account['frozen']
            total = amount + frozen
            # USDT 价格
            usdt_amount += Calculate().change_usdt_amount(total, currency)
            # BTC 价格
            btc_amount += Calculate().change_btc_amount(total, currency)

        INFO.logger.warning(f'理财-持仓 USDT总额：{usdt_amount}')
        INFO.logger.warning(f'理财-持仓 BTC总额：{btc_amount}')
        return usdt_amount, btc_amount

    @staticmethod
    def get_et_rewards_amount(user_id):
        # 获取当前资产
        account_list = SuperexActivity().task_et_rewards(user_id=user_id)
        # 折算
        usdt_amount = Decimal('0.0')
        btc_amount = Decimal('0.0')
        for account in account_list:
            currency = str(account['currency'])
            total_freeze = account['total_freeze']
            unfreeze = account['unfreeze']
            total = total_freeze + unfreeze
            # USDT 价格
            usdt_amount += Calculate().change_usdt_amount(total, currency)
            # BTC 价格
            btc_amount += Calculate().change_btc_amount(total, currency)

        INFO.logger.warning(f'ET奖励 USDT总额：{usdt_amount}')
        INFO.logger.warning(f'ET奖励 BTC总额：{btc_amount}')
        return usdt_amount, btc_amount

    @staticmethod
    def get_scs_amount(user_id):
        # 获取当前资产
        account_list = SuperexResource().activity_user_rewards(user_id=user_id)
        # 折算
        usdt_amount = Decimal('0.0')
        btc_amount = Decimal('0.0')
        for account in account_list:
            currency = str(account['currency'])
            total_freeze = account['total_freeze']
            unfreeze = account['unfreeze']
            total = total_freeze + unfreeze
            # USDT 价格
            usdt_amount += Calculate().change_usdt_amount(total, currency)
            # BTC 价格
            btc_amount += Calculate().change_btc_amount(total, currency)

        INFO.logger.warning(f'SCS奖励 USDT总额：{usdt_amount}')
        INFO.logger.warning(f'SCS奖励 BTC总额：{btc_amount}')
        return usdt_amount, btc_amount


if __name__ == '__main__':
    pass
