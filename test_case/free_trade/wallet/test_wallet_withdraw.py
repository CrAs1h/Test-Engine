from decimal import Decimal
from random import uniform
from time import sleep

import allure
import pytest
from pymysql.err import IntegrityError

from model.superex_free_trade import SuperexFreeTrade
from utils.database.mysql_control import MysqlDB
from utils.database.redis import RedisHandler
from utils.logging.log_decorator import INFO
from utils.requests_tools.request_control import HttpRequest
from utils.selenium.free_trade_browser import BlockchainBrowser
from . import *

"""
测试内容：
* 测试前请检查所有 【TODO】 内容
* 站内充值/提币（走自动审核，不会经过人工审核流程）
* 链上提币（走自动审核，不会经过人工审核流程）
"""


@allure.epic("自由区")
@allure.feature("云钱包")
@allure.severity("normal")
class TestWalletWithdraw:
    """
    需要设置的东西
    """
    # TODO 会自动获取请求的用户ID(也可手动填入，目前不支持其他账号)
    user_id = 20222008
    # TODO 测试的币名
    currency = 'burn'
    # TODO 测试的链名字
    protocol = 'bep20'
    # todo 接受账户 USERID，一般不用修改，(请确保接受者的钱包已经创建)
    receive_user_id = 20221021
    receive_address = ''
    # todo 是否是燃烧币
    is_burns = True
    # todo 提现金额
    withdraw_amount = 5
    # todo 链上提币地址，该地址为测试钱包的地址，一般不用修改
    withdraw_address = 'ckb1qzda0cr08m85hc8jlnfp3zer7xulejywt49kt2rr0vthye02fzayqh805exrnfnj0gd4culf'
    # 区块浏览器刷新频率
    refresh_time = 20
    # 扫块等待时间
    scan_block_time = 10
    """
    保存资产信息
    """
    # 平台钱包余额
    admin_wallet_main = 0
    # 平台TOKEN余额
    admin_wallet_token = 0
    # 给发送方增加资产数量（这也是初始化后的资产）
    add_amount = 1000
    # 需要使用的钱包池列表
    use_wallet_list = dict()
    """
    临时变量
    """
    currency_main_id = None
    # 是否是WEB3J 钱包
    is_web3j = False
    # 是否使用平台钱包
    use_admin_wallet = False
    # 区块浏览器
    browser_address = ''
    # 站内转账是否测试通过
    inner_transfer_success = False
    # 是否需要归集
    is_collection = False
    # 转账金额
    transfer_amount = 0
    # 平台钱包地址
    admin_address = ''
    receive_available = ''
    """
    币的基础信息
    """
    currency_id = None
    charge_min_amount = None
    withdraw_min_amount = None
    withdraw_max_amount = None
    auto_audit_amount = None
    currency_digit = None
    fee = None
    currency_address = None

    db = MysqlDB()
    r = RedisHandler()

    def setup_class(self):
        """
        保存一些基础信息
        :return:
        """
        INFO.logger.info(f"当前测试的币种：【{self.currency}】，使用的链：【{self.protocol}】")
        try:
            currency = SuperexFreeTrade.currency(currency=self.currency, protocol=self.protocol)[0]
            main_currency = SuperexFreeTrade.currency(protocol=self.protocol, currency_address='')

        except IndexError:
            raise IndexError('没有找到相对应的币或者链，请先配置 SuperexTrade.currency_chain')

        # 保存一些基础信息
        TestWalletWithdraw.currency_main_id = main_currency[0]['id']
        TestWalletWithdraw.init_protocol = self.protocol
        TestWalletWithdraw.currency_id = currency['id']
        TestWalletWithdraw.charge_min_amount = currency['inflow_min']
        TestWalletWithdraw.withdraw_min_amount = currency['outflow_min']
        TestWalletWithdraw.withdraw_max_amount = currency['outflow_max']
        TestWalletWithdraw.auto_audit_amount = currency['outflow_automatic']
        TestWalletWithdraw.currency_digit = currency['currency_digit']
        TestWalletWithdraw.fee = currency['outflow_fee']
        TestWalletWithdraw.currency_address = currency['currency_address']

        if currency['inflow_type'] == 0:
            INFO.logger.error('请注意当前币种无法进行充值')

        if currency['outflow_type'] == 0:
            INFO.logger.error('请注意当前币种无法进行提币')

        # TODO 获取接收方用户资产
        result = SuperexFreeTrade.spot_user_assets(user_id=self.receive_user_id, currency_id=self.currency_id)
        try:
            TestWalletWithdraw.receive_available = result[0]['available']
        except IndexError:
            TestWalletWithdraw.receive_available = Decimal('0')

        # 获取平台钱包钱包信息
        admin_wallet_id = SuperexFreeTrade.admin_address(protocal=self.protocol, status=1)[0]['id']
        # 保存平台TOKEN 的余额
        TestWalletWithdraw.admin_wallet_token = self.get_platform(admin_wallet_id, self.currency_id)
        # 保存平台主链币的余额
        TestWalletWithdraw.admin_wallet_main = self.get_platform(admin_wallet_id, self.currency_main_id)
        INFO.logger.warning(f"平台钱包目前主链币余额：{self.admin_wallet_main}")
        INFO.logger.warning(f"平台钱包目前代币余额：{self.admin_wallet_token}")

        # TODO 判断是否需要归集 改成 获取钱包池的数据
        all_wallet = SuperexFreeTrade.user_charge_address(currency=self.currency, order_by='amount desc')

        # 有单个钱包够的情况
        wallet_result = SuperexFreeTrade.user_charge_address(amount=f">={self.withdraw_amount}", currency=self.currency,
                                                             order_by='amount asc')
        if len(wallet_result) > 0:
            # 使用单个用户钱包的情况
            temp = dict()
            temp['amount'] = wallet_result[0]['amount']
            temp['freeze'] = wallet_result[0]['freeze']
            TestWalletWithdraw.use_wallet_list[wallet_result[0]['id']] = temp
            INFO.logger.error(f'使用一个钱包地址就可以完成提现:{self.use_wallet_list}')
        elif self.withdraw_amount <= self.admin_wallet_token:
            # 使用平台钱包的情况
            TestWalletWithdraw.use_admin_wallet = True
            INFO.logger.error(f'需要使用平台钱包地址转出')
        else:
            # 使用单个钱包的情况
            # 所有钱包的可用金额
            all_wallet_available = 0

            for wallet_item, index in all_wallet:
                # 可用金额 = 总金额 - 冻结
                available = wallet_item['amount'] - wallet_item['freeze']
                all_wallet_available += available

                temp = dict()
                temp['amount'] = wallet_item[index]['amount']
                temp['freeze'] = wallet_item[index]['freeze']
                TestWalletWithdraw.use_wallet_list[wallet_item[index]['id']] = temp

                if self.withdraw_amount <= all_wallet_available:
                    # 用户钱包之和够
                    TestWalletWithdraw.is_collection = True
                    INFO.logger.info(f'归集要使用【{len(self.use_wallet_list)}】个钱包')
                    INFO.logger.info(f'归集要使用的钱包信息：{self.use_wallet_list}')
                    break
            INFO.logger.error(f'需要使用多个钱包地址才能完成提现:{self.use_wallet_list}')

        # 判断是否是WEB3J地址
        if self.protocol in ['BEP20,ERC20']:
            self.is_web3j = True
        else:
            self.is_web3j = False

        # 确认用什么区块浏览器查询交易信息
        if self.protocol.lower() == 'bep20':
            TestWalletWithdraw.browser_address = BEP20_TX
        elif self.protocol.lower() == 'erc20':
            TestWalletWithdraw.browser_address = BEP20_TX
        elif self.protocol.lower() == 'solana':
            TestWalletWithdraw.browser_address = BEP20_TX
        else:
            raise ValueError('尚未支持该链的链上信息获取')

    def setup(self):
        # 给发送方(自己)增加资产
        try:
            _sql = (f"INSERT INTO `superex_free_trade`.`spot_user_assets` (`user_id`, `currency`,`protocol`,"
                    f"`currency_address`,`currency_id`, `available`,`frozen`,`create_time`) "
                    f"VALUES ( {self.user_id}, '{self.currency}','{self.protocol}', '{self.currency_address}',"
                    f"'{self.currency_id}',{self.add_amount}, 0,'2024-01-01 00:00:00')")
            self.db.execute(_sql)
        except IntegrityError:
            _sql = (f"update superex_free_trade.spot_user_assets set available={self.add_amount},frozen=0 "
                    f"where currency_id='{self.currency_id}' and user_id={self.user_id}")
            self.db.execute(_sql)

        # 增加 USDT 资产
        try:
            _sql = (f"INSERT INTO `superex_free_trade`.`spot_user_assets` (`user_id`, `currency`,`protocol`,"
                    f"`currency_address`,`currency_id`, `available`,`frozen`,`create_time`) "
                    f"VALUES ( {self.user_id}, 'usdt','1', '1','1',{self.add_amount}, 0,'2024-01-01 00:00:00')")
            self.db.execute(_sql)
        except IntegrityError:
            _sql = (f"update superex_free_trade.spot_user_assets set available={self.add_amount},frozen=0 "
                    f"where currency='usdt' and user_id={self.user_id}")
            self.db.execute(_sql)
        INFO.logger.info(f'已增加发送方资产：{self.add_amount}')

    @pytest.mark.run(order=2)
    @allure.story("充值/提现 - 站内 - 小额自动审核")
    def test_assert_wallet_address(self):
        """
        根据数据库已有的钱包地址（除自己外），给任意两个人分别转账，然后断言
        STEP 获取收款方钱包地址
        STEP 生成在最小提币数量，和自动审核数量之间的随机提币金额
        STEP 判断是否需要归集还是使用平台钱包转账
        # 自动审核门槛，没有暂不处理的订单，总提币金额要大于入金金额(充值 + 划入 - 提现 - 划出)，总的提币次数要小于平台设置的总次数
        站内转账不收取手续费
        STEP 断言资产和转账记录表
        :return:
        """
        # 获取接受者的钱包地址
        if self.is_web3j:
            wallet_list = SuperexFreeTrade.user_charge_address(
                protocol="in 'erc20','bep20'",
                user_id=self.receive_user_id
            )
        else:
            wallet_list = SuperexFreeTrade.user_charge_address(
                currency=self.currency,
                protocol=f"'{self.protocol}'",
                user_id=self.receive_user_id
            )

        if len(wallet_list) != 1:
            raise ValueError(f"接收者用户ID：{self.receive_user_id},找不到对应的钱包地址")
        else:
            TestWalletWithdraw.receive_address = wallet_list[0]['address']
            INFO.logger.info(f'接收者ID:{self.receive_user_id}, 钱包地址：{self.receive_address}')

        # 生成在最小提币数量，和自动审核数量之间的随机提币金额
        if float(self.auto_audit_amount) == 0:
            TestWalletWithdraw.transfer_amount = float(self.withdraw_min_amount)
        else:
            TestWalletWithdraw.transfer_amount = round(
                uniform(float(self.withdraw_min_amount), float(self.auto_audit_amount)), 3
            )

        INFO.logger.info('发起站内转账')
        self.send_withdraw(self.transfer_amount, self.receive_address)
        INFO.logger.info('站内转账发起成功')

        # todo 获取订单信息
        order_info = SuperexFreeTrade.internal_transfer_order(user_id=self.user_id, currency_chain_id=self.currency_id,
                                                              from_user_id=self.user_id, account_type=1,
                                                              account=self.receive_user_id,
                                                              currency=self.currency, protocol=self.protocol,
                                                              currency_address=self.currency_address,
                                                              amount=self.transfer_amount, fee=0,
                                                              total=self.transfer_amount,
                                                              type=2, status=1)
        if len(order_info) == 1:
            status = order_info[0]['status']
            _id = order_info[0]['id']
            # 意味要走审核，否则就是提现成功，走断言
            if status == 0:
                result = HttpRequest.post(f'/manager/wallet-order/confirm/{_id}', client='admin', verify=False)
                assert result['data'], '后台审核结果断言失败'
        else:
            raise AssertionError(f"查询提现订单时断言错误，当前订单为[{len(order_info)}]")

        # 断言资产信息
        """
        发送方
        """
        send_available = Decimal(str(self.add_amount)) - Decimal(str(self.transfer_amount))
        SuperexFreeTrade.spot_user_assets(user_id=self.user_id, currency=self.currency, available=str(send_available),
                                          _assert=True)
        SuperexFreeTrade.internal_transfer_order(user_id=self.user_id, currency_chain_id=self.currency_id,
                                                 from_user_id=self.user_id, account_type=1,
                                                 account=self.receive_user_id,
                                                 currency=self.currency, protocol=self.protocol,
                                                 currency_address=self.currency_address,
                                                 amount=self.transfer_amount, fee=0,
                                                 total=self.transfer_amount,
                                                 type=2, status=2, _assert=True)
        """
        接收方
        """
        available = Decimal(str(self.receive_available)) + Decimal(str(self.transfer_amount))
        SuperexFreeTrade.spot_user_assets(user_id=self.receive_user_id, currency=self.currency,
                                          available=str(available), _assert=True)
        SuperexFreeTrade.internal_transfer_order(user_id=self.user_id, currency_chain_id=self.currency_id,
                                                 from_user_id=self.user_id, account_type=1,
                                                 account=self.receive_user_id,
                                                 currency=self.currency, protocol=self.protocol,
                                                 currency_address=self.currency_address,
                                                 amount=self.transfer_amount, fee=0,
                                                 total=self.transfer_amount,
                                                 type=1, status=2, _assert=True)
        # 标记通过，让链上转账开始执行
        SuperexFreeTrade.inner_transfer_success = True
        SuperexFreeTrade.available = send_available

    @pytest.mark.run(order=3)
    @allure.story("提现 - 链上")
    def test_transfer_in_blockchain(self):
        # 如果站内转账的测试用例执行失败，那么将不执行链上转账
        if not self.inner_transfer_success:
            return

        # 获取平台钱包地址
        admin_address_result = SuperexFreeTrade.admin_address(protocol=self.protocol, status=1, is_deleted=0)
        if len(admin_address_result) >= 1:
            TestWalletWithdraw.admin_address = admin_address_result[0]['address']
        else:
            raise AssertionError('该链存在多个平台钱包地址，或者找不到任何钱包地址，请核实！')

        # TODO 转账金额, 后续可以生成其他转账金额
        TestWalletWithdraw.transfer_amount = self.withdraw_min_amount

        INFO.logger.info('发起链上转账')
        self.send_withdraw(self.transfer_amount, self.withdraw_address)
        INFO.logger.info('链上转账发起成功')

        # todo 断言发起转账后资产冻结
        # 当前代币
        SuperexFreeTrade.spot_user_assets(user_id=self.user_id, currency_id=self.currency_id,
                                          availble=self.add_amount - self.transfer_amount,
                                          forzen=self.transfer_amount, _assert=True)
        # USDT
        SuperexFreeTrade.spot_user_assets(user_id=self.user_id, currency_id=self.currency_id,
                                          availble=self.add_amount - self.fee,
                                          forzen=self.fee, _assert=True)
        # 获取订单信息
        order_info = SuperexFreeTrade.user_currency_order(user_id=self.user_id, currency_chain_id=self.currency_id,
                                                          protocol=self.init_protocol, currency=self.currency,
                                                          from_address=self.admin_address,
                                                          to_address=self.withdraw_address,
                                                          amount=self.transfer_amount, total=self.transfer_amount,
                                                          type=2,
                                                          status='<> 2')
        if len(order_info) == 1:
            status = order_info[0]['status']
            _id = order_info[0]['id']
            # 意味要走审核，否则就是提现成功，走断言
            if status == 0:
                result = HttpRequest.post(f'/manager/wallet-order/confirm/{_id}', client='admin', verify=False)
                assert result['data'], '后台审核结果断言失败'
        else:
            raise AssertionError(f"查询提现订单时断言错误，当前订单为[{len(order_info)}]")

        INFO.logger.error(f"【FROM】{self.admin_address}")
        INFO.logger.error(f"【TO】{self.withdraw_address}")

        """
        # 判断是否要充值Gas 或者直接使用平台钱包
        """
        if self.use_admin_wallet:
            # 使用平台钱包，无需充值Gas 无需归集
            _hash = order_info[0]['tx_id']
            f = getattr(BlockchainBrowser(self.browser_address + _hash), str(self.protocol).lower())()
            self.admin_assert(f)
        else:
            if self.is_collection:
                # 使用用户钱包(多个钱包，需要归集)
                for item in self.use_wallet_list:
                    pass
            else:
                # 单个钱包直接充值GAS 不需要归集
                self.one_user_assert()

    def one_user_assert(self):
        """
        STEP 1 断言GAS充值订单
        """
        # 断言充值订单是否生成
        order_info = SuperexFreeTrade.user_currency_order(_assert=True)
        charge_hash = order_info[0]['tx_id']
        # 主链币浏览器
        f_main = getattr(BlockchainBrowser(self.browser_address + charge_hash), str(self.protocol).lower() + '_main')()
        while True:
            # 循环内做确认中的状态断言
            transactions = next(f_main)
            value = transactions.value
            gas = transactions.gas
            from_address = transactions.from_address
            to_address = transactions.to_address
            height = transactions.height
            if transactions.status:
                break

            sleep(self.refresh_time)

        # 等待系统同步
        INFO.logger.info('链上订单状态发生变更')
        self.synchronous_height(height)

        """
        循环外做确认到账的断言
        """
        assert Decimal(str(value)) == self.transfer_amount
        assert str(from_address).lower() == str(self.admin_wallet).lower()
        assert str(to_address).lower() == str(self.withdraw_address).lower()

        SuperexFreeTrade.user_currency_order(user_id=self.user_id, currency_chain_id=self.currency_id,
                                             protocol=self.protocol, currency=self.currency,
                                             from_address=self.admin_address, to_address=self.withdraw_address, gas=gas,
                                             amount=self.transfer_amount, fee=self.fee, total=self.transfer_amount,
                                             type=2,
                                             status=2, _assert=True)
        """
        STEP 2 断言转账订单
        """
        # 拿到转账订单的hash
        # Token 浏览器
        f = getattr(BlockchainBrowser(self.browser_address), str(self.protocol).lower())()

    def admin_assert(self, f):
        while True:
            # 循环内做确认中的状态断言
            transactions = next(f)
            value = transactions.value
            gas = transactions.gas
            from_address = transactions.from_address
            to_address = transactions.to_address
            height = transactions.height
            if transactions.status:
                break

            sleep(self.refresh_time)

        # 等待系统同步
        INFO.logger.info('链上订单状态发生变更')
        # 打印交易历史
        INFO.logger.error(f"【链上交易信息】{transactions.__dict__}")
        # 等待扫块的定时同步订单状态，这边使用最长的等待时间
        self.synchronous_height(height)

        """
        循环外做确认到账的断言
        """
        assert Decimal(str(value)) == self.transfer_amount
        assert str(from_address).lower() == str(self.admin_wallet).lower()
        assert str(to_address).lower() == str(self.withdraw_address).lower()

        SuperexFreeTrade.user_currency_order(user_id=self.user_id, currency_chain_id=self.currency_id,
                                             protocol=self.protocol, currency=self.currency,
                                             from_address=self.admin_address, to_address=self.withdraw_address, gas=gas,
                                             amount=self.transfer_amount, fee=self.fee, total=self.transfer_amount,
                                             type=2,
                                             status=2, _assert=True)
        # 断言用户资产
        SuperexFreeTrade.spot_user_assets(user_id=self.user_id, currency=self.currency,
                                          available=str(self.add_amount - self.transfer_amount),
                                          frozen=str(0), _assert=True)
        SuperexFreeTrade.spot_user_assets(user_id=self.user_id, currency='usdt',
                                          available=str(self.add_amount - self.fee),
                                          frozen=str(0), _assert=True)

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
        params['currency'] = self.currency
        params['protocol'] = self.init_protocol
        params['startIndex'] = height
        params['endIndex'] = height

        INFO.logger.info('')
        INFO.logger.info('请求同步区块高度')
        HttpRequest.post(url=f'/manager/wallet-order/block-reload', data=params, client='admin', verify=False)
        sleep(self.scan_block_time)

    def send_withdraw(self, transfer_amount, address):
        # todo 往 REDIS 写入验证码
        self.r.set_string('user:validateCode:1-34554435354', 111111)
        self.r.set_string('user:validateCode:test_engine_0001@gmail.com', 111111)

        # 组装请求
        data = dict()
        data['address'] = address
        data['num'] = str(transfer_amount)
        data['mailCode'] = '111111'
        data['phoneCode'] = '111111'
        # TODO
        result = HttpRequest.post(url=f'/wallet/wallet/withdraw/{self.currency_id}', params=data, client='app',
                                  verify=False)
        assert result['data']
        INFO.logger.info(f"转账金额：{transfer_amount}，转账审核门槛：{self.auto_audit_amount}")

    @staticmethod
    def get_platform(wallet_id, currency_id):
        """
        获取平台账户资产
        :param wallet_id:
        :param currency_id:
        :return:
        """
        params_balances = dict()
        params_balances['currencyId'] = currency_id
        params_balances['id'] = wallet_id
        # 查询余额
        INFO.logger.info('')
        INFO.logger.info('请求后台查询平台账户余额')
        result = HttpRequest.post(url=f'/v3/free/private/balances', data=params_balances, client='admin',
                                  verify=False)
        balance = result['data'][currency_id]
        return balance


if __name__ == '__main__':
    pass
