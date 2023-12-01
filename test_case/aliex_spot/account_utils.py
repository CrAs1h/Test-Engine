# _*_ coding: utf-8 _*_
# Time:     2023/12/1 18:06
# Author:   Otter.Lin
# Describe:
from decimal import Decimal

from requests import get

from model.superex_trade import SuperexTrade
from model.superex_otc import SuperexOtc
from model.superex_activity import SuperexActivity
from model.superex_finance import SuperexFinance
from model.superex_resource import SuperexResource
from utils.logging.log_decorator import INFO
from utils.context_function.calculate import Calculate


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


def get_swap_position_amount(user_id):
    """
    获取盈亏
    :param user_id:
    :return:
    """
    base_url = 'http://swap.test.svc.cluster.local'
    header = {
        "language": "zh-TC",
        'userId': str(user_id)
    }
    # 折算
    usdt_amount = Decimal('0.0')
    btc_amount = Decimal('0.0')
    earnings_result = get(url=base_url + f'/swap/position/all', headers=header).json()
    earnings = Decimal(str(earnings_result['data'][0]['profit']))
    # USDT 价格
    usdt_amount += Calculate().change_usdt_amount(earnings, 'usdt')
    # BTC 价格
    btc_amount += Calculate().change_btc_amount(earnings, 'usdt')

    INFO.logger.warning(f'合约 未实现盈亏USDT总额：{usdt_amount}')
    INFO.logger.warning(f'合约 未实现盈亏BTC总额：{btc_amount}')
    return usdt_amount, btc_amount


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

def get_charge_amount(user_id):
    amount = 0
    for item in SuperexTrade.user_currency_order(user_id=user_id,type=)
def get_transfer_amount(user_id):
    pass
def get_current_spot_account(user_id):
    # 现货
    spot_usdt_amount, spot_btc_amount = get_spot_amount(user_id)
    # ET奖励资产 涵活动赠送的SCS
    et_rewards_usdt_amount, et_rewards_btc_amount = get_et_rewards_amount(user_id)
    # Scs奖励资产
    scs_usdt_amount, scs_btc_amount = get_scs_amount(user_id)

    usdt_total = (spot_usdt_amount + et_rewards_usdt_amount + scs_usdt_amount)
    btc_total = (spot_btc_amount + + et_rewards_btc_amount + scs_btc_amount)
