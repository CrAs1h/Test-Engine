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
from model.superex_big_data import SuperexBigData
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
    # base_url = 'http://swap.test.svc.cluster.local'
    base_url = 'http://192.168.10.218:51019/'
    header = {
        "language": "zh-TC",
        'userId': str(user_id)
    }
    # 折算
    usdt_amount = Decimal('0.0')
    btc_amount = Decimal('0.0')
    earnings_result = get(url=base_url + f'/swap/position/all', headers=header).json()
    for item in earnings_result['data']:
        # USDT 价格
        usdt_amount += Calculate().change_usdt_amount(item['profit'], 'usdt')
        # BTC 价格
        btc_amount += Calculate().change_btc_amount(item['profit'], 'usdt')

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


def get_charge_amount(user_id, create_time='') -> Decimal:
    """
    获取充值订单金额
    :param user_id:
    :param create_time:
    :return:
    """
    amount = Decimal('0.0')
    if create_time:
        data = SuperexTrade.user_currency_order(user_id=user_id, type='in (1,11)', status='in (4,6)',
                                                create_time=f">='{create_time}'")
    else:
        data = SuperexTrade.user_currency_order(user_id=user_id, type='in (1,11)', status='in (4,6)')

    for item in data:
        amount += item['amount'] * item['new_price']
    INFO.logger.warning(f'充值 USDT总额：{amount}')
    return amount


def get_withdraw_amount(user_id, create_time="") -> Decimal:
    """
    获取提现订单金额
    :param user_id:
    :param create_time:
    :return:
    """
    amount = Decimal('0.0')
    if create_time:
        data = SuperexTrade.user_currency_order(user_id=user_id, type='in (1,11)', status='in (4,6)',
                                                create_time=f">='{create_time}'")
    else:
        data = SuperexTrade.user_currency_order(user_id=user_id, type='in (1,11)', status='in (4,6)')
    for item in data:
        amount += item['amount'] * item['new_price']
    INFO.logger.warning(f'提现 USDT总额：{amount}')
    return amount


def get_transfer_in_amount(user_id, create_time, transfer_type='all') -> Decimal:
    """
    获取转入订单
    :param user_id:
    :param create_time:
    :param transfer_type: all、spot、swap、p2p
    :return:
    """
    amount = Decimal('0.0')
    if transfer_type == 'all':
        temp_type = '(1,2,3,4,5,6,7,8)'
    elif transfer_type == 'spot':
        temp_type = '(2,4,6,8)'
    elif transfer_type == 'swap':
        temp_type = '(3,5,7)'
    else:
        raise ValueError('transfer_type 请输入正确的类型')
    data = SuperexTrade.user_currency_order(
        user_id=user_id,
        status=2,
        is_exception='0',
        create_time=f">= '{create_time}'",
        type=f'in {temp_type}'
    )
    for item in data:
        amount += item['amount'] * item['new_price']
    INFO.logger.warning(f'转入 USDT总额：{amount}')
    return amount


def get_transfer_out_amount(user_id, create_time, transfer_type='all') -> Decimal:
    """
    获取转出订单
    :param user_id:
    :param create_time:
    :param transfer_type: all、spot、swap、p2p
    :return:
    """
    amount = Decimal('0.0')
    if transfer_type == 'all':
        temp_type = '(1,2,3,4,5,6,7,8)'
    elif transfer_type == 'spot':
        temp_type = '(1,3,5,7)'
    elif transfer_type == 'swap':
        temp_type = '(4,6,8)'
    else:
        raise ValueError('transfer_type 请输入正确的类型')
    data = SuperexTrade.user_currency_order(
        user_id=user_id,
        status=2,
        is_exception='0',
        create_time=f">= '{create_time}'",
        type=f'in {temp_type}'
    )
    for item in data:
        amount += item['amount'] * item['new_price']
    INFO.logger.warning(f'转入 USDT总额：{amount}')
    return amount


def get_current_spot_account(user_id):
    # 现货
    spot_usdt_amount, spot_btc_amount = get_spot_amount(user_id)
    # ET奖励资产 涵活动赠送的SCS
    et_rewards_usdt_amount, et_rewards_btc_amount = get_et_rewards_amount(user_id)
    # Scs奖励资产
    scs_usdt_amount, scs_btc_amount = get_scs_amount(user_id)
    usdt_total = (spot_usdt_amount + et_rewards_usdt_amount + scs_usdt_amount)
    btc_total = (spot_btc_amount + + et_rewards_btc_amount + scs_btc_amount)
    return usdt_total, btc_total


def get_wallet_account(user_id):
    # 现货
    spot_usdt_amount, spot_btc_amount = get_spot_amount(user_id)
    # 合约
    swap_usdt_amount, swap_btc_amount = get_swap_amount(user_id)
    # 合约未实现盈亏
    swap_earnings_usdt_amount, swap_earnings_btc_amount = get_swap_position_amount(user_id)
    # P2P资产
    p2p_usdt_amount, p2p_btc_amount = get_p2p_amount(user_id)
    # 理财-利息资产
    finance_interest_usdt_amount, finance_interest_btc_amount = get_finance_amount(user_id)
    # 理财-持仓资产
    finance_deposit_usdt_amount, finance_deposit_btc_amount = get_finance_deposit_amount(user_id)
    # ET奖励资产 涵活动赠送的SCS
    et_rewards_usdt_amount, et_rewards_btc_amount = get_et_rewards_amount(user_id)
    # Scs奖励资产
    scs_usdt_amount, scs_btc_amount = get_scs_amount(user_id)

    usdt_total = (spot_usdt_amount + swap_usdt_amount + swap_earnings_usdt_amount + p2p_usdt_amount +
                  finance_deposit_usdt_amount + finance_interest_usdt_amount + et_rewards_usdt_amount +
                  scs_usdt_amount)
    return usdt_total


def avg_price(user_id, _amount, currency):
    """
    计算币种的最新价,
    :param user_id:
    :param _amount: 交易钱的资产
    :param currency:
    :return:
    """

    amount = _amount
    # 获取当前的最新价
    result = SuperexBigData.user_currency_avg(user_id=user_id, currency=currency)
    if result:
        last_avg_price = result[0]['avg_usdt']
    else:
        last_avg_price = Calculate().change_usdt_amount(1, str(currency))

    # 交易订单部分
    order_data = SuperexTrade.spot_order_record(user_id=user_id, symbol=f"like '%{currency}%'")
    for order in order_data:
        total_currency = order['total_currency']
        number = order['trade_number']

        if total_currency == 'usdt':
            current_price = order['price']
        else:
            current_price = Calculate().change_usdt_amount(order['price'], total_currency)
        #  计算品均价
        last_avg_price = (last_avg_price * amount + current_price * number) / (amount + number)
        # 累计资金
        amount += number

    # 充值订单部分
    charge_order = SuperexTrade.user_currency_order(user_id=user_id, currency=currency, type='1', status='in (2,6)')
    for _charge_order in charge_order:
        total_currency = _charge_order['currency']
        number = _charge_order['amount']

        if total_currency == 'usdt':
            # 不处理USDT
            continue
        else:
            current_price = _charge_order['new_price']
        #  计算品均价
        last_avg_price = (last_avg_price * amount + current_price * number) / (amount + number)
        # 累计资金
        amount += number
    return last_avg_price
