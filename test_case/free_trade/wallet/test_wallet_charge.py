from decimal import Decimal
from time import sleep

import allure

from model.superex_free_trade import SuperexFreeTrade
from utils.database.mysql_control import MysqlDB
from utils.database.redis import RedisHandler
from utils.logging.log_decorator import INFO
from utils.requests_tools.request_control import HttpRequest
from utils.selenium.free_trade_browser import BlockchainBrowser
from . import *

"""
测试内容：
* 断言充值订单、用户资产表、用户钱包的资产表
"""


@allure.epic("自由区")
@allure.feature("云钱包")
@allure.severity("normal")
class TestWalletCharge:
    # TODO 交易哈希
    hash = '4aBWe6KJU3gcrZnmpuGzgwKqddQD7KwzyqLQQTs4vTtJoz9jxfdF8T9UUCpcaAjGqKe72v1F3u4wRDdXvccbREPx'
    # TODO 测试的币名(一定要注意大小写)
    currency = 'catwifhat'
    # TODO 测试的链名字
    protocol = 'solana'
    # TOdo 是否是燃烧币
    is_burns = True
    # TODO 用户ID
    user_id = 20221002
    # TODO 浏览器刷新频率
    refresh_time = 20
    # TODO 等待扫块的定时同步订单状态，如果无法手动同步高度则时间为 * 20
    scan_block_time = 10
    """
    * 下面为临时变量
    """
    # 用户资产余额
    available = 0
    # 钱包地址可用余额
    wallet_available = 0
    # 钱包地址冻结金额
    wallet_frozen = 0
    # 充币地址
    charge_address = None
    # 用户钱包地址资产
    user_wallet_assets = 0
    # 浏览器地址
    browser_address = ''
    """
    * 币的信息
    """
    currency_id = None
    charge_min_amount = None
    currency_address = None
    # 充币状态
    charge_status = None

    db = MysqlDB()
    r = RedisHandler()

    def setup_class(self):
        # 获取币种当前信息
        INFO.logger.info(f"当前测试的币种：【{self.currency}】，使用的链：【{self.protocol}】")
        try:
            currency = SuperexFreeTrade.currency(currency=self.currency, protocol=self.protocol)[0]
            # 保存一些基础信息
            TestWalletCharge.currency_id = currency['id']
            TestWalletCharge.charge_min_amount = currency['inflow_min']
            TestWalletCharge.charge_status = currency['inflow_type']
            TestWalletCharge.currency_address = currency['currency_address']
        except IndexError:
            raise IndexError('没有找到相对应的币或者链')

        if self.protocol in ['BEP20,ERC20']:
            self.is_web3j = True
        else:
            self.is_web3j = False

        # 获取用户资产余额
        assets_result = SuperexFreeTrade.spot_user_assets(user_id=self.user_id, currency_id=self.currency_id)
        try:
            TestWalletCharge.available = assets_result[0]['available']
        except IndexError:
            TestWalletCharge.available = 0

        # TODO 获取钱包地址 修改请求地址
        INFO.logger.info('请求获取钱包充值地址')
        result = HttpRequest.post(url=f'/wallet/user-wallet-address/recharge-address/{self.currency_id}', client='app',
                                  verify=False)
        TestWalletCharge.charge_address = result['data']['address']

        # 通过地址查询用户钱包地址的资产
        if self.is_web3j:
            wallet_assets = SuperexFreeTrade.wallet_address_assets(user_id=self.user_id, currency_id=self.currency_id,
                                                                   protocol="in 'erc20','bep20'")
        else:
            wallet_assets = SuperexFreeTrade.wallet_address_assets(user_id=self.user_id, currency_id=self.currency_id,
                                                                   protocol=self.protocol)
        if len(wallet_assets) == 1:
            TestWalletCharge.wallet_available = wallet_assets[0]['available']
            TestWalletCharge.wallet_frozen = wallet_assets[0]['frozen']
        else:
            TestWalletCharge.wallet_available = Decimal('0')
            TestWalletCharge.wallet_frozen = Decimal('0')

        # 提醒
        if currency['inflow_type'] == 0:
            INFO.logger.error('请注意当前币种无法进行充值')

        if currency['outflow_type'] == 0:
            INFO.logger.error('请注意当前币种无法进行提币')

        # 确认用什么区块浏览器查询交易信息
        if self.protocol.lower() == 'bep20':
            TestWalletCharge.browser_address = BEP20_TX + self.hash
        elif self.protocol.lower() == 'erc20':
            TestWalletCharge.browser_address = ERC20_TX + self.hash
        elif self.protocol.lower() == 'solana':
            TestWalletCharge.browser_address = SOLANA_TX + self.hash
        else:
            raise ValueError('尚未支持该链的链上信息获取')

    def test_online_charge(self):
        """
        :return:
        """
        INFO.logger.error(f"【充值地址】{self.charge_address}")
        INFO.logger.error(f"【最小充币数量】{self.charge_min_amount}")
        INFO.logger.error(f"【交易ID】{self.hash}")
        INFO.logger.info(f'充值区块浏览器连接：{self.browser_address}')

        f = getattr(BlockchainBrowser(self.browser_address), str(self.protocol).lower())(self.is_burns)

        while True:
            # 循环内做确认中的状态断言
            transactions = next(f)
            value = Decimal(str(transactions.value))
            gas = transactions.gas
            from_address = transactions.from_address
            to_address = transactions.to_address
            height = transactions.height
            token_name = transactions.token_name
            confirm_num = transactions.confirm_num

            if transactions.status:
                break

            sleep(self.refresh_time)

        INFO.logger.warning('链上订单状态发生变更')
        # 打印交易历史
        INFO.logger.error(f"【链上交易信息】{transactions.__dict__}")
        # 等待扫块的定时同步订单状态，这边使用最长的等待时间
        self.synchronous_height(height)

        # TODO 断言充值订单
        result = SuperexFreeTrade.chain_transfer_order(user_id=self.user_id, currency_id=self.currency_id,
                                                       protocol=self.protocol, currency=self.currency,
                                                       currency_address=self.currency_address,
                                                       from_address=from_address, to_address=to_address,
                                                       tx_id=self.hash,
                                                       amount=value, gas=gas, total=value, type=1, status=2,
                                                       _assert=True)
        # 用户资产数据
        SuperexFreeTrade.spot_user_assets(user_id=self.user_id, currency_id=self.currency_id,
                                          protocol=self.protocol, available=self.available + value, _assert=True)
        # 用户钱包资产数据
        SuperexFreeTrade.wallet_address_assets(user_id=self.user_id, currency_id=self.currency_id,
                                               protocol=self.protocol, available=self.wallet_available + value,
                                               frozen=self.wallet_frozen, _assert=True)

    def synchronous_height(self, height):
        """
        同步区块高度
        :param height:
        :return:
        """
        if height == 0:
            sleep(self.scan_block_time * 20)
            return
        params = dict()
        params['currencyId'] = self.currency_id
        params['protocol'] = self.protocol.upper()
        params['startIndex'] = height
        params['endIndex'] = height

        INFO.logger.info('')
        INFO.logger.info('请求同步区块高度')
        HttpRequest.post(url=f'/manager/v3/free/block-reload', params=params, client='admin', verify=False)
        sleep(self.scan_block_time)


if __name__ == '__main__':
    pass
