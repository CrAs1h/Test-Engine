# _*_ coding: utf-8 _*_
# Time:     2023/12/1 18:06
# Author:   Otter.Lin
# Describe:
from decimal import Decimal
from random import uniform

from bson import Decimal128, Int64

from model.superex_activity import SuperexActivity
from model.superex_big_data import SuperexBigData
from model.superex_finance import SuperexFinance
from model.superex_free_trade import SuperexFreeTrade
from model.superex_otc import SuperexOtc
from model.superex_resource import SuperexResource
from model.superex_trade import SuperexTrade
from utils.context_function.calculate import Calculate
from utils.context_function.time import TimeUtils
from utils.database.impala import Impala
from utils.database.mongo_control import MongoDB
from utils.database.redis import RedisUtils
from utils.logging.log_decorator import INFO

c = Calculate()
r = RedisUtils()


def get_spot_amount(user_id, is_account=True, price='mysql'):
    """
    获取现货的资产总值
    :param user_id:
    :param is_account:
    :param price: redis,mysql
    :return:
    """
    # 获取现货当前资产
    spot_account_list = SuperexTrade().spot_user_assets(user_id=user_id)
    # 币种数据
    coin_list = dict()
    # 现货折算
    spot_usdt_amount = Decimal('0.0')
    spot_btc_amount = Decimal('0.0')
    for account in spot_account_list:
        currency = account['currency']
        available = account['available']
        frozen = account['frozen']
        total = available + frozen
        if total == Decimal('0'):
            continue

        if price == 'mysql':
            # USDT 价格
            spot_usdt_amount += c.change_usdt_big_data(total, currency)
        else:
            spot_usdt_amount += c.change_usdt_amount(total, currency)
        # BTC 价格
        spot_btc_amount += c.change_btc_big_data(total, currency)

        if not coin_list.__contains__(str(currency)):
            coin_list[currency] = dict()
            coin_list[currency]['amount'] = Decimal('0.0')
            coin_list[currency]['usdt'] = Decimal('0.0')
            coin_list[currency]['btc'] = Decimal('0.0')

        coin_list[currency]['amount'] = coin_list[currency]['amount'] + total
        coin_list[currency]['usdt'] = coin_list[currency]['usdt'] + c.change_usdt_big_data(total, currency)
        coin_list[currency]['btc'] = coin_list[currency]['btc'] + c.change_btc_big_data(total, currency)

    if is_account:
        INFO.logger.warning(f'现货 USDT总额：{spot_usdt_amount}')
        INFO.logger.warning(f'现货 BTC总额：{spot_btc_amount}')
        return spot_usdt_amount, spot_btc_amount
    else:
        return coin_list


def get_swap_amount(user_id, is_account=True, price='mysql'):
    """
    获取合约的资产总值
    :param user_id:
    :param is_account:
    :param price:
    :return:
    """
    coin_list = dict()
    # 获取合约当前资产
    account_list = SuperexTrade().swap_front_user_assets(user_id=user_id)
    # 折算
    usdt_amount = Decimal('0.0')
    btc_amount = Decimal('0.0')
    for account in account_list:
        currency = str(account['currency'])
        available = account['available']

        if price == 'mysql':
            # USDT 价格
            usdt_amount += c.change_usdt_big_data(available, currency)
        else:
            usdt_amount += c.change_usdt_amount(available, currency)
        # BTC 价格
        btc_amount += Calculate().change_btc_big_data(available, currency)
        if not coin_list.__contains__(str(currency)):
            coin_list[currency] = dict()
            coin_list[currency]['amount'] = Decimal('0.0')
            coin_list[currency]['usdt'] = Decimal('0.0')
            coin_list[currency]['btc'] = Decimal('0.0')

        coin_list[currency]['amount'] = coin_list[currency]['amount'] + available
        coin_list[currency]['usdt'] = coin_list[currency]['usdt'] + c.change_usdt_big_data(available, currency)
        coin_list[currency]['btc'] = coin_list[currency]['btc'] + c.change_btc_big_data(available, currency)

    if is_account:
        INFO.logger.warning(f'合约 USDT总额：{usdt_amount}')
        INFO.logger.warning(f'合约 BTC总额：{btc_amount}')
        return usdt_amount, btc_amount
    else:
        return coin_list


def get_swap_position_amount(user_id):
    """
    获取盈亏
    :param user_id:
    :return:
    """
    # 折算
    usdt_amount = Decimal('0.0')
    btc_amount = Decimal('0.0')
    data = SuperexTrade.swap_front_position(user_id=user_id)
    for item in data:
        # 获取当前最新价
        symbol = item['symbol']
        new_price = SuperexBigData.currency_new_price(
            symbol=f"{symbol}",
            price_type='1',
            order_by='update_time desc',
            _is_print=False
        )[0]['new_price']

        cost_open = item['cost_open']
        if item['direction'] == 1:
            usdt_er = (new_price - cost_open) / cost_open * Decimal(str(item['volume'])) * item['contract_size']
        elif item['direction'] == 2:
            usdt_er = (cost_open - new_price) / cost_open * Decimal(str(item['volume'])) * item['contract_size']
        else:
            raise ValueError('方向错误')
        usdt_amount += usdt_er
        btc_amount += c.change_btc_big_data(usdt_er, 'usdt')
    INFO.logger.warning(f'合约未实现盈亏 USDT总额：{usdt_amount}')
    INFO.logger.warning(f'合约未实现盈亏 BTC总额：{btc_amount}')
    return usdt_amount, btc_amount


def get_swap_position_amount_list(user_id):
    """
    获取盈亏
    仓位名称，张数，盈亏USDT，盈亏BTC
    :param user_id:
    :return:
    """
    # 币种数据
    coin_list = dict()
    data = SuperexTrade.swap_front_position(user_id=user_id)
    for item in data:
        # 获取当前最新价
        symbol = item['symbol']
        currency = str(symbol).split('_')[0]
        new_price = SuperexBigData.currency_new_price(
            symbol=f"{symbol}",
            price_type='1',
            order_by='update_time desc',
            _is_print=False
        )[0]['new_price']

        cost_open = item['cost_open']
        if item['direction'] == 1:
            usdt_er = (new_price - cost_open) / cost_open * Decimal(str(item['volume'])) * item['contract_size']
        elif item['direction'] == 2:
            usdt_er = (cost_open - new_price) / cost_open * Decimal(str(item['volume'])) * item['contract_size']
        else:
            raise ValueError('方向错误')
        if not coin_list.__contains__(currency):
            coin_list[currency] = dict()
            coin_list[currency]['amount'] = Decimal('0.0')
            coin_list[currency]['usdt'] = Decimal('0.0')
            coin_list[currency]['btc'] = Decimal('0.0')

        coin_list[currency]['amount'] = coin_list[currency]['amount'] + item['volume']
        coin_list[currency]['usdt'] = coin_list[currency]['usdt'] + usdt_er
        coin_list[currency]['btc'] = coin_list[currency]['btc'] + c.change_btc_big_data(usdt_er, 'usdt')

    return coin_list


def get_p2p_amount(user_id, is_account=True, price='mysql'):
    """
    获取P2P资产
    :param user_id:
    :param is_account:
    :param price:
    :return:
    """
    # 获取P2P当前资产
    account_list = SuperexOtc().otc_user_assets(user_id=user_id)
    # 币种数据
    coin_list = dict()
    # 折算
    usdt_amount = Decimal('0.0')
    btc_amount = Decimal('0.0')
    for account in account_list:
        currency = str(account['currency'])
        available = account['available']
        cash_deposit = account['cash_deposit']
        frozen = account['frozen']
        total = available + cash_deposit + frozen

        if price == 'mysql':
            # USDT 价格
            usdt_amount += c.change_usdt_big_data(total, currency)
        else:
            usdt_amount += c.change_usdt_amount(total, currency)
        # BTC 价格
        btc_amount += Calculate().change_btc_big_data(total, currency)

        if not coin_list.__contains__(str(currency)):
            coin_list[currency] = dict()
            coin_list[currency]['amount'] = Decimal('0.0')
            coin_list[currency]['usdt'] = Decimal('0.0')
            coin_list[currency]['btc'] = Decimal('0.0')

        coin_list[currency]['amount'] = total
        coin_list[currency]['usdt'] = coin_list[currency]['usdt'] + c.change_usdt_big_data(total, currency)
        coin_list[currency]['btc'] = coin_list[currency]['btc'] + c.change_btc_big_data(total, currency)

    if is_account:
        INFO.logger.warning(f'P2P USDT总额：{usdt_amount}')
        INFO.logger.warning(f'P2P BTC总额：{btc_amount}')
        return usdt_amount, btc_amount
    else:
        return coin_list


def get_free_spot_amount(user_id, is_account=True):
    """
    获取自由区资产
    :param user_id:
    :param is_account:
    :return:
    """
    # 获取当前资产
    account_list = SuperexFreeTrade().spot_user_assets(user_id=user_id)
    # 币种数据
    coin_list = dict()
    # 折算
    usdt_amount = Decimal('0.0')
    btc_amount = Decimal('0.0')
    for account in account_list:
        currency = str(account['currency'])
        currency_id = str(account['currency_id'])
        available = account['available']
        frozen = account['frozen']
        total = available + frozen

        usdt_amount += c.change_free_spot_usdt_amount(total, currency_id)
        btc_amount += Calculate().change_free_spot_btc_amount(total, currency_id)

        if not coin_list.__contains__(str(currency_id)):
            coin_list[currency_id] = dict()
            coin_list[currency_id]['amount'] = Decimal('0.0')
            coin_list[currency_id]['usdt'] = Decimal('0.0')
            coin_list[currency_id]['btc'] = Decimal('0.0')

        coin_list[currency_id]['amount'] = total
        coin_list[currency_id]['usdt'] = coin_list[currency_id]['usdt'] + c.change_free_spot_usdt_amount(total,
                                                                                                         currency_id)
        coin_list[currency_id]['btc'] = coin_list[currency_id]['btc'] + c.change_free_spot_btc_amount(total,
                                                                                                      currency_id)

    if is_account:
        INFO.logger.warning(f'自由区 USDT总额：{usdt_amount}')
        INFO.logger.warning(f'自由区 BTC总额：{btc_amount}')
        return usdt_amount, btc_amount
    else:
        return coin_list


def get_finance_amount(user_id, is_account=True):
    """
    :param user_id:
    :param is_account:
    :return:
    """
    # 获取当前资产
    account_list = SuperexFinance().account(user_id=user_id)
    # 币种数据
    coin_list = dict()
    # 折算
    usdt_amount = Decimal('0.0')
    btc_amount = Decimal('0.0')
    for account in account_list:
        currency = str(account['currency'])
        balance = account['balance']

        usdt_amount += c.change_btc_big_data(balance, currency)
        # BTC 价格
        btc_amount += Calculate().change_btc_big_data(balance, currency)

        if not coin_list.__contains__(str(currency)):
            coin_list[currency] = dict()
            coin_list[currency]['amount'] = Decimal('0.0')
            coin_list[currency]['usdt'] = Decimal('0.0')
            coin_list[currency]['btc'] = Decimal('0.0')

        coin_list[currency]['amount'] = balance
        coin_list[currency]['usdt'] = coin_list[currency]['usdt'] + c.change_usdt_big_data(balance, currency)
        coin_list[currency]['btc'] = coin_list[currency]['btc'] + c.change_btc_big_data(balance, currency)

    if is_account:
        INFO.logger.warning(f'理财-利息 USDT总额：{usdt_amount}')
        INFO.logger.warning(f'理财-利息 BTC总额：{btc_amount}')
        return usdt_amount, btc_amount
    else:
        return coin_list


def get_finance_deposit_amount(user_id, is_account=True):
    """
        获取现货的资产总值
        :param user_id:
        :param is_account:
        :return:
        """
    # 获取当前资产
    account_list = SuperexFinance().deposit(user_id=user_id, state='in (1,2)')
    # 币种数据
    coin_list = dict()
    # 折算
    usdt_amount = Decimal('0.0')
    btc_amount = Decimal('0.0')
    for account in account_list:
        currency = str(account['currency'])
        amount = account['amount']
        # USDT 价格
        usdt_amount += Calculate().change_usdt_big_data(amount, currency)
        # BTC 价格
        btc_amount += Calculate().change_btc_big_data(amount, currency)
        if not coin_list.__contains__(str(currency)):
            coin_list[currency] = dict()
            coin_list[currency]['amount'] = Decimal('0.0')
            coin_list[currency]['usdt'] = Decimal('0.0')
            coin_list[currency]['btc'] = Decimal('0.0')

        coin_list[currency]['amount'] = coin_list[currency]['amount'] + amount
        coin_list[currency]['usdt'] = coin_list[currency]['usdt'] + c.change_usdt_big_data(amount, currency)
        coin_list[currency]['btc'] = coin_list[currency]['btc'] + c.change_btc_big_data(amount, currency)

    if is_account:
        INFO.logger.warning(f'理财-持仓 USDT总额：{usdt_amount}')
        INFO.logger.warning(f'理财-持仓 BTC总额：{btc_amount}')
        return usdt_amount, btc_amount
    else:
        return coin_list


def get_et_rewards_amount(user_id, is_account=True, price='mysql'):
    """
    :param user_id:
    :param is_account:
    :param price:
    :return:
    """
    coin_list = dict()
    # 获取当前资产
    account_list = SuperexActivity().task_et_rewards(user_id=user_id)
    # 折算
    usdt_amount = Decimal('0.0')
    btc_amount = Decimal('0.0')
    for account in account_list:
        currency = str(account['currency'])
        total_freeze = account['total_freeze']
        unfreeze = account['unfreeze']
        total = total_freeze - unfreeze
        if price == 'mysql':
            # USDT 价格
            usdt_amount += c.change_usdt_big_data(total, currency)
        else:
            usdt_amount += c.change_usdt_amount(total, currency)
        # BTC 价格
        btc_amount += Calculate().change_btc_big_data(total, currency)
        if not coin_list.__contains__(str(currency)):
            coin_list[currency] = dict()
            coin_list[currency]['amount'] = Decimal('0.0')
            coin_list[currency]['usdt'] = Decimal('0.0')
            coin_list[currency]['btc'] = Decimal('0.0')

        coin_list[currency]['amount'] = coin_list[currency]['amount'] + total
        coin_list[currency]['usdt'] = coin_list[currency]['usdt'] + c.change_usdt_big_data(total, currency)
        coin_list[currency]['btc'] = coin_list[currency]['btc'] + c.change_btc_big_data(total, currency)

    if is_account:
        INFO.logger.warning(f'ET奖励 USDT总额：{usdt_amount}')
        INFO.logger.warning(f'ET奖励 BTC总额：{btc_amount}')
        return usdt_amount, btc_amount
    else:
        return coin_list


def get_scs_amount(user_id, is_account=True, price='mysql'):
    """
    :param user_id:
    :param is_account:
    :param price:
    :return:
    """
    coin_list = dict()
    # 获取当前资产
    account_list = SuperexResource().activity_user_rewards(user_id=user_id)
    # 折算
    usdt_amount = Decimal('0.0')
    btc_amount = Decimal('0.0')
    for account in account_list:
        currency = str(account['currency'])
        total_freeze = account['total_freeze']
        unfreeze = account['unfreeze']
        total = total_freeze - unfreeze
        if price == 'mysql':
            # USDT 价格
            usdt_amount += c.change_usdt_big_data(total, currency)
        else:
            usdt_amount += c.change_usdt_amount(total, currency)
        # BTC 价格
        btc_amount += Calculate().change_btc_big_data(total, currency)
        if not coin_list.__contains__(str(currency)):
            coin_list[currency] = dict()
            coin_list[currency]['amount'] = Decimal('0.0')
            coin_list[currency]['usdt'] = Decimal('0.0')
            coin_list[currency]['btc'] = Decimal('0.0')

        coin_list[currency]['amount'] = coin_list[currency]['amount'] + total
        coin_list[currency]['usdt'] = coin_list[currency]['usdt'] + c.change_usdt_big_data(total, currency)
        coin_list[currency]['btc'] = coin_list[currency]['btc'] + c.change_btc_big_data(total, currency)

    if is_account:
        INFO.logger.warning(f'SCS奖励 USDT总额：{usdt_amount}')
        INFO.logger.warning(f'SCS奖励 BTC总额：{btc_amount}')
        return usdt_amount, btc_amount
    else:
        return coin_list


def get_charge_amount(user_id, update_time='', is_account=True, is_yesterday=False,is_free_account=False):
    """
    获取充值订单金额
    :param user_id:
    :param update_time:
    :param is_account:
    :param is_yesterday: 是否是昨天一天的数据
    :param is_free_account: 是否是自由区账户
    :return:
    """
    coin_list = dict()
    amount = Decimal('0.0')
    if is_yesterday:
        today_time = str(TimeUtils().get_now_time('D', 'datetime'))
        yesterday_time = str(TimeUtils.calculate_time(time_format='D', time_type='datetime', days=-1))
        data = SuperexTrade.user_currency_order(
            user_id=user_id, type='in (1,11)', status='2', update_time=f"between '{yesterday_time}' and '{today_time}'",
            _is_print=False
        )
        new_data = SuperexTrade.internal_transfer_order(
            user_id=user_id, type='1', status='2', update_time=f"between '{yesterday_time}' and '{today_time}'",
            _is_print=False
        )
        free_data = SuperexFreeTrade.chain_transfer_order(
            user_id=user_id, type='in (1,11)', status='2', update_time=f"between '{yesterday_time}' and '{today_time}'",
            _is_print=False
        )
        free_inner = SuperexFreeTrade.internal_transfer_order(
            user_id=user_id, type='in (1,11)', status='2', update_time=f"between '{yesterday_time}' and '{today_time}'",
            _is_print=False
        )
    elif update_time:
        data = SuperexTrade.user_currency_order(
            user_id=user_id, type='in (1,11)', status='in (2)', update_time=f">='{update_time}'", _is_print=False
        )
        new_data = SuperexTrade.internal_transfer_order(
            user_id=user_id, type='1', status='2', update_time=f">='{update_time}'", _is_print=False
        )
        free_data = SuperexFreeTrade.chain_transfer_order(
            user_id=user_id, type='in (1,11)', status='2', update_time=f">='{update_time}'", _is_print=False
        )
        free_inner = SuperexFreeTrade.internal_transfer_order(
            user_id=user_id, type='in (1,11)', status='2', update_time=f">='{update_time}'", _is_print=False
        )
    else:
        data = SuperexTrade.user_currency_order(user_id=user_id, type='in (1,11)', status='in (2)')
        new_data = SuperexTrade.internal_transfer_order(user_id=user_id, type='1', status='2')
        free_data = SuperexFreeTrade.chain_transfer_order(user_id=user_id, type='in (1,11)', status='2', )
        free_inner = SuperexFreeTrade.internal_transfer_order(user_id=user_id, type='in (1,11)', status='2', )

    for item in data:
        currency = item['currency']
        amount += item['amount'] * item['new_price']

        if not coin_list.__contains__(str(currency)):
            coin_list[currency] = dict()
            coin_list[currency]['amount'] = Decimal('0.0')
            coin_list[currency]['usdt'] = Decimal('0.0')
            coin_list[currency]['btc'] = Decimal('0.0')

        coin_list[currency]['amount'] = coin_list[currency]['amount'] + item['amount'] * item['new_price']
        coin_list[currency]['usdt'] = coin_list[currency]['usdt'] + item['amount'] * item['new_price']
        coin_list[currency]['btc'] = coin_list[currency]['btc'] + c.change_btc_big_data(amount, currency)

    for item in new_data:
        currency = item['currency']
        amount += c.change_usdt_amount(item['amount'], currency)

        if not coin_list.__contains__(str(currency)):
            coin_list[currency] = dict()
            coin_list[currency]['amount'] = Decimal('0.0')
            coin_list[currency]['usdt'] = Decimal('0.0')
            coin_list[currency]['btc'] = Decimal('0.0')

        coin_list[currency]['amount'] = coin_list[currency]['amount'] + c.change_usdt_amount(item['amount'], currency)
        coin_list[currency]['usdt'] = coin_list[currency]['usdt'] + c.change_usdt_amount(item['amount'], currency)
        coin_list[currency]['btc'] = coin_list[currency]['btc'] + c.change_btc_big_data(amount, currency)

    # 新增自由区统计
    if is_free_account:
        for item in free_data:
            amount += item['amount'] * item['new_price']
        for item in free_inner:
            amount += item['usdt_total']
    if is_account:
        return amount
    else:
        return coin_list


def get_withdraw_amount(user_id, update_time="", is_account=True, is_yesterday=False,is_free_account=False):
    """
    获取提现订单金额
    :param user_id:
    :param update_time:
    :param is_account:
    :param is_yesterday:
    :return:
    """
    free_data = []
    coin_list = dict()
    amount = Decimal('0.0')
    if is_yesterday:
        today_time = str(TimeUtils().get_now_time('D', 'datetime'))
        yesterday_time = str(TimeUtils.calculate_time(time_format='D', time_type='datetime', days=-1))
        data = SuperexTrade.user_currency_order(
            user_id=user_id, type='in (2,12)', status='2',
            update_time=f"between '{yesterday_time}' and '{today_time}'", _is_print=False
        )
        new_data = SuperexTrade.internal_transfer_order(
            user_id=user_id, type='in (2,12)', status='2', update_time=f"between '{yesterday_time}' and '{today_time}'",
            _is_print=False
        )
        free_data = SuperexFreeTrade.chain_transfer_order(
            user_id=user_id, type='in (2,12)', status='2', update_time=f"between '{yesterday_time}' and '{today_time}'",
            _is_print=False
        )
        free_inner = SuperexFreeTrade.internal_transfer_order(
            user_id=user_id, type='in (2,12)', status='2', update_time=f"between '{yesterday_time}' and '{today_time}'",
            _is_print=False
        )
    elif update_time:
        data = SuperexTrade.user_currency_order(user_id=user_id, type='in (2,12)', status='in (2)',
                                                update_time=f">='{update_time}'")
        new_data = SuperexTrade.internal_transfer_order(user_id=user_id, type='in (2,12)', status='2',
                                                        update_time=f">='{update_time}'")
        free_data = SuperexFreeTrade.chain_transfer_order(user_id=user_id, type='in (2,12)', status='2',
                                                          update_time=f">='{update_time}'")
        free_inner = SuperexFreeTrade.internal_transfer_order(user_id=user_id, type='in (2,12)', status='2',
                                                              update_time=f">='{update_time}'")
    else:
        data = SuperexTrade.user_currency_order(user_id=user_id, type='in (2,12)', status='in (2)')
        new_data = SuperexTrade.internal_transfer_order(user_id=user_id, type='in (2,12)', status='2')
        free_data = SuperexFreeTrade.chain_transfer_order(user_id=user_id, type='in (2,12)', status='2')
        free_inner = SuperexFreeTrade.internal_transfer_order(user_id=user_id, type='in (2,12)', status='2')
    for item in data:
        currency = item['currency']
        amount += item['amount'] * item['new_price']
        if not coin_list.__contains__(str(currency)):
            coin_list[currency] = dict()
            coin_list[currency]['amount'] = Decimal('0.0')
            coin_list[currency]['usdt'] = Decimal('0.0')
            coin_list[currency]['btc'] = Decimal('0.0')

        coin_list[currency]['amount'] = coin_list[currency]['usdt'] + item['amount'] * item['new_price']
        coin_list[currency]['usdt'] = coin_list[currency]['usdt'] + item['amount'] * item['new_price']
        coin_list[currency]['btc'] = coin_list[currency]['btc'] + c.change_btc_big_data(amount, currency)
    for item in new_data:
        currency = item['currency']
        amount += c.change_usdt_amount(item['amount'], currency)
        if not coin_list.__contains__(str(currency)):
            coin_list[currency] = dict()
            coin_list[currency]['amount'] = Decimal('0.0')
            coin_list[currency]['usdt'] = Decimal('0.0')
            coin_list[currency]['btc'] = Decimal('0.0')

        coin_list[currency]['amount'] = coin_list[currency]['usdt'] +c.change_usdt_amount(item['amount'], currency)
        coin_list[currency]['usdt'] = coin_list[currency]['usdt'] + c.change_usdt_amount(item['amount'], currency)
        coin_list[currency]['btc'] = coin_list[currency]['btc'] + c.change_btc_big_data(amount, currency)
    # 新增自由区统计
    if is_free_account:
        for item in free_data:
            amount += item['amount'] * item['new_price']
        for item in free_inner:
            amount += item['usdt_total']

    if is_account:
        return amount
    else:
        return coin_list


def get_spot_trade(user_id, currency):
    """
    获取现货买币订单
    :param user_id:
    :param currency: 获取交易数量
    :return:
    """
    today = TimeUtils.get_now_time(time_format='D', time_type='datetime')

    order_list = SuperexBigData.spot_order_record(
        create_time=f">'{str(today)}'",
        user_id=user_id,
    )
    buy = Decimal('0')
    shell = Decimal('0')
    for order in order_list:
        symbol = order['symbol']
        # 1 买， 2 卖
        trade_type = order['trade_type']
        usdt_price = order['usdt_price']
        if currency in symbol:
            left, right = str(symbol).split('_')
            if trade_type == 1:
                # 买币
                if currency == left:
                    buy += usdt_price
                elif currency == right:
                    shell += usdt_price
            elif trade_type == 2:
                # 卖币
                if currency == left:
                    shell += usdt_price
                elif currency == right:
                    buy += usdt_price
            else:
                raise ValueError('trade_type error')
    return buy, shell


def get_transfer_in_amount(user_id, update_time='', transfer_type='all', is_account=True, is_yesterday=False):
    """
    获取转入订单
    :param user_id:
    :param update_time:
    :param transfer_type: all、spot、swap、p2p
    :param is_account
    :param is_yesterday
    :return:
    """
    coin_list = dict()
    amount = Decimal('0.0')
    if transfer_type == 'all':
        temp_type = '(2,3,4,5,6,7,8,10)'
    elif transfer_type == 'spot':
        temp_type = '(2,4,6,8,10)'
    elif transfer_type == 'swap':
        temp_type = '(3,5,7)'
    else:
        raise ValueError('transfer_type 请输入正确的类型')
    if is_yesterday:
        today_time = str(TimeUtils().get_now_time('D', 'datetime'))
        yesterday_time = str(TimeUtils.calculate_time(time_format='D', time_type='datetime', days=-1))
        data = SuperexTrade.transfer_order(
            user_id=user_id,
            status=2,
            update_time=f"between '{yesterday_time}' and '{today_time}'",
            type=f'in {temp_type}',
            _is_print=False
        )
    else:
        data = SuperexTrade.transfer_order(
            user_id=user_id,
            status=2,
            update_time=f">= '{update_time}'",
            type=f'in {temp_type}',
            _is_print=False
        )
    for item in data:
        currency = item['currency']
        amount += item['amount'] * item['new_price']
        if not coin_list.__contains__(str(currency)):
            coin_list[currency] = dict()
            coin_list[currency]['amount'] = Decimal('0.0')
            coin_list[currency]['usdt'] = Decimal('0.0')
            coin_list[currency]['btc'] = Decimal('0.0')

        coin_list[currency]['amount'] = coin_list[currency]['usdt'] + item['amount'] * item['new_price']
        coin_list[currency]['usdt'] = coin_list[currency]['usdt'] + item['amount'] * item['new_price']
        coin_list[currency]['btc'] = coin_list[currency]['btc'] + c.change_btc_big_data(amount, currency)

    if is_account:
        return amount
    else:
        return coin_list


def get_transfer_out_amount(user_id, update_time='', transfer_type='all', is_account=True, is_yesterday=False):
    """
    获取转出订单
    :param user_id:
    :param update_time:
    :param transfer_type: all、spot、swap、p2p
    :param is_account:
    :param is_yesterday:
    :return:
    """
    coin_list = dict()
    amount = Decimal('0.0')
    if transfer_type == 'all':
        temp_type = '(1,3,4,5,6,7,8,9)'
    elif transfer_type == 'spot':
        temp_type = '(1,3,5,7,9)'
    elif transfer_type == 'swap':
        temp_type = '(4,6,8)'
    else:
        raise ValueError('transfer_type 请输入正确的类型')
    if is_yesterday:
        today_time = str(TimeUtils().get_now_time('D', 'datetime'))
        yesterday_time = str(TimeUtils.calculate_time(time_format='D', time_type='datetime', days=-1))
        data = SuperexTrade.transfer_order(
            user_id=user_id,
            status=2,
            update_time=f"between '{yesterday_time}' and '{today_time}'",
            type=f'in {temp_type}',
            _is_print=False
        )
    else:
        data = SuperexTrade.transfer_order(
            user_id=user_id,
            status=2,
            update_time=f">= '{update_time}'",
            type=f'in {temp_type}',
            _is_print=False
        )
    for item in data:
        currency = item['currency']
        amount += item['amount'] * item['new_price']
        if not coin_list.__contains__(str(currency)):
            coin_list[currency] = dict()
            coin_list[currency]['amount'] = Decimal('0.0')
            coin_list[currency]['usdt'] = Decimal('0.0')
            coin_list[currency]['btc'] = Decimal('0.0')

        coin_list[currency]['amount'] = coin_list[currency]['usdt'] + item['amount'] * item['new_price']
        coin_list[currency]['usdt'] = coin_list[currency]['usdt'] + item['amount'] * item['new_price']
        coin_list[currency]['btc'] = coin_list[currency]['btc'] + c.change_btc_big_data(amount, currency)

    if is_account:
        return amount
    else:
        return coin_list


def get_current_spot_account(user_id):
    # 现货
    spot_usdt_amount, spot_btc_amount = get_spot_amount(user_id, price='redis')
    # ET奖励资产 涵活动赠送的SCS
    et_rewards_usdt_amount, et_rewards_btc_amount = get_et_rewards_amount(user_id, price='redis')
    # Scs奖励资产
    scs_usdt_amount, scs_btc_amount = get_scs_amount(user_id, price='redis')
    usdt_total = (spot_usdt_amount + et_rewards_usdt_amount + scs_usdt_amount)
    btc_total = (spot_btc_amount + + et_rewards_btc_amount + scs_btc_amount)
    return usdt_total, btc_total


def get_wallet_account(user_id):
    # 现货
    spot_usdt_amount, spot_btc_amount = get_spot_amount(user_id, price='redis')
    # 合约
    swap_usdt_amount, swap_btc_amount = get_swap_amount(user_id, price='redis')
    # 合约未实现盈亏
    swap_earnings_usdt_amount, swap_earnings_btc_amount = get_swap_position_amount(user_id)
    # P2P资产
    p2p_usdt_amount, p2p_btc_amount = get_p2p_amount(user_id, price='redis')
    # 理财-利息资产
    finance_interest_usdt_amount, finance_interest_btc_amount = get_finance_amount(user_id)
    # 理财-持仓资产
    finance_deposit_usdt_amount, finance_deposit_btc_amount = get_finance_deposit_amount(user_id)
    # ET奖励资产 涵活动赠送的SCS
    et_rewards_usdt_amount, et_rewards_btc_amount = get_et_rewards_amount(user_id, price='redis')
    # Scs奖励资产
    scs_usdt_amount, scs_btc_amount = get_scs_amount(user_id, price='redis')
    # freespot
    free_usdt, free_btc = get_free_spot_amount(user_id)

    usdt_total = (spot_usdt_amount + swap_usdt_amount + swap_earnings_usdt_amount + p2p_usdt_amount +
                  finance_deposit_usdt_amount + finance_interest_usdt_amount + et_rewards_usdt_amount +
                  scs_usdt_amount + free_usdt)
    return usdt_total


def avg_price(user_id, _amount, last_price, currency, time):
    """
    计算币种的最新价,
    :param user_id:
    :param _amount: 交易钱的资产
    :param last_price:最后一次平均价
    :param currency:
    :param time: 订单查询范围
    :return:
    """
    amount = _amount
    # amount = SuperexTrade.spot_user_assets(user_id=user_id, currency=currency)[0]['available']
    if last_price == Decimal('0.0'):
        last_avg_price = Calculate().change_usdt_big_data(1, str(currency))
    else:
        last_avg_price = last_price

    # 交易订单部分
    order_data = SuperexTrade.spot_order_record(
        user_id=user_id,

        symbol=f"like '%{currency}%'",
        create_time=f">='{time}'",
        order_by='create_time desc,id desc'
    )
    for order in order_data:
        total_currency = order['total_currency']
        number = order['trade_number']

        if total_currency == 'usdt':
            current_price = order['price']
        else:
            current_price = Calculate().change_usdt_big_data(order['price'], total_currency)
        #  计算品均价
        last_avg_price = (last_avg_price * amount + current_price * number) / (amount + number)

        amount += number

    # 充值订单部分
    charge_order = SuperexTrade.user_currency_order(
        user_id=user_id,
        currency=currency,
        type='1',
        status='in (2,6)',
        create_time=f">='{time}'"
    )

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

        amount += number
    return last_avg_price


def get_coin_account(user_id) -> dict:
    """
    获取所有币种的资产和
    :param user_id:
    :return:
    """
    # 现货
    spot_list = get_spot_amount(user_id, is_account=False)
    # 合约
    swap_list = get_swap_amount(user_id, is_account=False)
    # 合约未实现盈亏
    swap_earnings_list = get_swap_position_amount_list(user_id)
    # P2P资产
    p2p_list = get_p2p_amount(user_id, is_account=False)
    # 理财-利息资产
    finance_interest_list = get_finance_amount(user_id, is_account=False)
    # 理财-持仓资产
    finance_deposit_list = get_finance_deposit_amount(user_id, is_account=False)
    # ET奖励资产 涵活动赠送的SCS
    et_rewards_list = get_et_rewards_amount(user_id, is_account=False)
    # Scs奖励资产
    scs_list = get_scs_amount(user_id, is_account=False)
    # 该用户的所有币种
    all_coin_type = (spot_list | swap_list | swap_earnings_list | p2p_list | finance_deposit_list |
                     finance_interest_list | et_rewards_list | scs_list)
    # 币种的资产
    all_coin = dict()
    # 初始化数据
    for key in all_coin_type.keys():
        d = {'amount': Decimal('0.0'), 'usdt': Decimal('0.0'), 'btc': Decimal('0.0')}
        all_coin[key] = d

    for key, value in spot_list.items():
        all_coin[key]['amount'] = all_coin[key]['amount'] + value['amount']
        all_coin[key]['usdt'] = all_coin[key]['usdt'] + value['usdt']
        all_coin[key]['btc'] = all_coin[key]['btc'] + value['btc']
    for key, value in swap_list.items():
        all_coin[key]['amount'] = all_coin[key]['amount'] + value['amount']
        all_coin[key]['usdt'] = all_coin[key]['usdt'] + value['usdt']
        all_coin[key]['btc'] = all_coin[key]['btc'] + value['btc']
    for key, value in swap_earnings_list.items():
        all_coin[key]['amount'] = all_coin[key]['amount'] + value['amount']
        all_coin[key]['usdt'] = all_coin[key]['usdt'] + value['usdt']
        all_coin[key]['btc'] = all_coin[key]['btc'] + value['btc']
    for key, value in p2p_list.items():
        all_coin[key]['amount'] = all_coin[key]['amount'] + value['amount']
        all_coin[key]['usdt'] = all_coin[key]['usdt'] + value['usdt']
        all_coin[key]['btc'] = all_coin[key]['btc'] + value['btc']
    for key, value in finance_deposit_list.items():
        all_coin[key]['amount'] = all_coin[key]['amount'] + value['amount']
        all_coin[key]['usdt'] = all_coin[key]['usdt'] + value['usdt']
        all_coin[key]['btc'] = all_coin[key]['btc'] + value['btc']
    for key, value in finance_interest_list.items():
        all_coin[key]['amount'] = all_coin[key]['amount'] + value['amount']
        all_coin[key]['usdt'] = all_coin[key]['usdt'] + value['usdt']
        all_coin[key]['btc'] = all_coin[key]['btc'] + value['btc']
    for key, value in et_rewards_list.items():
        all_coin[key]['amount'] = all_coin[key]['amount'] + value['amount']
        all_coin[key]['usdt'] = all_coin[key]['usdt'] + value['usdt']
        all_coin[key]['btc'] = all_coin[key]['btc'] + value['btc']
    for key, value in scs_list.items():
        all_coin[key]['amount'] = all_coin[key]['amount'] + value['amount']
        all_coin[key]['usdt'] = all_coin[key]['usdt'] + value['usdt']
        all_coin[key]['btc'] = all_coin[key]['btc'] + value['btc']
    return all_coin


def add_day(user_id):
    mongo_db = MongoDB('superex', 'user_assets_statistics_wallet_day')
    imp = Impala('ads')
    for x in range(-33, -20):
        print(x)
        now = TimeUtils().calculate_time(time_format='D', time_type='datetime', days=x)
        _now = TimeUtils().calculate_time(now, time_type='datetime', hours=-8)

        print(now)
        data = {
            '_id': str(now) + ".000_" + str(user_id),
            'user_id': Decimal128(str(user_id)),
            'total_usdt': str(round(uniform(0, 20000), 6)),
            'position_usdt': str(round(uniform(0, 20000), 6)),
            'create_time': _now
        }
        print(data)
        sql = (f"INSERT INTO TABLE ads.ads_user_assets_statistics_wallet_day partition(dt='{str(_now)[:10]}') "
               f"values('{data['_id']}',{user_id},{float(data['total_usdt'])},{float(data['position_usdt'])},'{now}')")
        print(sql)
        mongo_db.insert_one(data)
        imp.execute(sql)


def add_spot_seven_day(user_id):
    mongo_db = MongoDB('superex', 'user_assets_statistics_spot_day')
    imp = Impala('ads')
    for x in range(-35, 1):
        now = TimeUtils().calculate_time(time_format='D', time_type='datetime', days=x)
        _now = TimeUtils().calculate_time(now, time_type='datetime', hours=-8)

        _id = str(now) + ".000_" + str(user_id)
        usdt = str(round(uniform(0, 20000), 6))
        data = {
            '_id': _id,
            'user_id': Int64(user_id),
            'total_usdt': usdt,
            'create_time': _now
        }
        print(data)
        mongo_db.insert_one(data)

        ads_now = TimeUtils().calculate_time(time_format='D', time_type='str', days=x) + ' 00:00:00'
        ads_time = TimeUtils().calculate_time(now, time_format='D', time_type='str', days=-1)

        sql = (f"INSERT INTO ads_user_assets_statistics_spot_day PARTITION(dt='{ads_time}') "
               f"VALUES('{_id}',{user_id},{usdt},'{ads_now}')")
        print(sql)
        imp.execute(sql)
        print()


if __name__ == '__main__':
    get_charge_amount(20221002)
