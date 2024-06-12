from decimal import Decimal
from random import uniform
from time import sleep

import allure
import pytest
from pymysql.err import IntegrityError

from model.superex_free_trade import SuperexFreeTrade
from utils.cache_process.cache_control import CacheHandler
from utils.context_function.calculate import Calculate
from utils.database.mysql_control import MysqlDB
from utils.database.redis import RedisHandler
from utils.logging.log_decorator import INFO
from utils.requests_tools.request_control import HttpRequest
from utils.selenium.free_trade_browser import BlockchainBrowser
from . import *
"""
测试内容：
* 用户前台获取钱包地址 / 创建钱包
* 站内充值/提币（走自动审核，不会经过人工审核流程）
* 链上提币（走自动审核，不会经过人工审核流程）

注意事项：
* 测试通过后，会删除现货资产、充提记录、划转记录，见【test_teardown】（测试失败不会删除，方便排查日志）
* 测试前请检查所有 【TODO】 内容
* 本脚本只在测试环境运行
"""


@allure.epic("自由区")
@allure.feature("云钱包")
@allure.severity("normal")
class TestWalletWithdraw:
    # TODO 会自动获取请求的用户ID(也可手动填入，目前不支持其他账号)
    user_id = 20220957
    # TODO 测试的币名
    currency = 'ckb'
    # TODO 测试的链名字
    protocol = 'nervos'
    # todo 是否是WEB3J 钱包
    is_web3j = False
    # todo 接受账户 USERID，一般不用修改，(请确保接受者的钱包已经创建)
    receive_user_id = 20220958
    # todo 提现金额
    withdraw_amount = 10
    # todo 区块浏览器刷新频率
    refresh_time = 20
    # todo 链上提币地址，该地址为测试钱包的地址，一般不用修改
    withdraw_address = 'ckb1qzda0cr08m85hc8jlnfp3zer7xulejywt49kt2rr0vthywaa50xwsq2qfwp9caz6cle02fzayqh805exrnfnj0gd4culf'
    # todo 扫块等待时间
    scan_block_time = 10
    # 需要使用的钱包池列表
    use_wallet_list = dict()
    # 是否使用平台钱包
    use_admin_wallet = False
    # 平台钱包余额
    admin_wallet = 0
    # 区块浏览器
    browser_address = ''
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

    db = MysqlDB()
    r = RedisHandler()

    def setup_class(self):
        """
        保存一些基础信息
        :return:
        """
        INFO.logger.info(f"当前测试的币种：【{self.currency}】，使用的链：【{self.protocol}】")
        try:
            currency = SuperexFreeTrade.chain(currency=self.currency, protocol=self.protocol)[0]
        except IndexError:
            raise IndexError('没有找到相对应的币或者链，请先配置 SuperexTrade.currency_chain')
        # 保存一些基础信息
        TestWalletWithdraw.init_protocol = self.protocol
        TestWalletWithdraw.currency_id = currency['id']
        TestWalletWithdraw.charge_min_amount = currency['inflow_min']
        TestWalletWithdraw.withdraw_min_amount = currency['outflow_min']
        TestWalletWithdraw.withdraw_max_amount = currency['outflow_max']
        TestWalletWithdraw.auto_audit_amount = currency['outflow_automatic']
        TestWalletWithdraw.currency_digit = currency['currency_digit']
        TestWalletWithdraw.fee = currency['outflow_fee']

        if currency['inflow_type'] == 0:
            INFO.logger.error('请注意当前币种无法进行充值')

        if currency['outflow_type'] == 0:
            INFO.logger.error('请注意当前币种无法进行提币')

        if currency['status'] == 0:
            INFO.logger.error('请注意当前币种已经禁用')

        # TODO 获取接收方用户资产
        result = SuperexFreeTrade.spot_user_assets(user_id=self.receive_user_id, currency_id=self.currency_id)
        try:
            TestWalletWithdraw.receive_available = result[0]['available']
        except IndexError:
            TestWalletWithdraw.receive_available = Decimal('0')

        # 该链正在被使用的平台钱包
        admin_wallet_result = SuperexFreeTrade.admin_address(protocal=self.protocol, currency_id=self.currency_id,
                                                             status=1)
        TestWalletWithdraw.wallet_amount = admin_wallet_result[0]['amount']

        # todo 获取用户钱包池资产
        # 有钱包够的情况
        wallet_result = SuperexFreeTrade.user_charge_address(amount=f">={self.withdraw_amount}", currency=self.currency,
                                                             order_by='amount asc')
        all_wallet = SuperexFreeTrade.user_charge_address(currency=self.currency, order_by='amount desc')
        all_wallet_sum = 0

        for item in all_wallet:
            # 可用金额 = 总金额 - 冻结
            availble = item['amount'] - item['freeze']
            all_wallet_sum += availble

            temp = dict()
            temp['amount'] = wallet_result[0]['amount']
            temp['freeze'] = wallet_result[0]['freeze']
            TestWalletWithdraw.use_wallet_list[item[0]['id']] = temp

            if self.withdraw_amount <= all_wallet_sum:
                # 用户钱包之和够
                user_wallet_amount_sum_enough = True
                break
            else:
                user_wallet_amount_sum_enough = False

        if len(wallet_result) > 0:
            # 使用单个用户钱包的情况
            temp = dict()
            temp['amount'] = wallet_result[0]['amount']
            temp['freeze'] = wallet_result[0]['freeze']
            TestWalletWithdraw.use_wallet_list[wallet_result[0]['id']] = temp
        elif self.withdraw_amount <= self.admin_wallet:
            # 使用平台钱包的情况
            TestWalletWithdraw.use_admin_wallet = True
        elif user_wallet_amount_sum_enough:
            # 使用多个用户钱包的情况
            pass
        else:
            raise ValueError('用户钱包之和都不够提现')

        if self.protocol in ['BEP20,ERC20']:
            self.is_web3j = True
        else:
            self.is_web3j = False

        # 确认用什么区块浏览器查询交易信息
        if self.protocol.lower() == 'bep20':
            TestWalletWithdraw.browser_address = BEP20 + self.hash
        elif self.protocol.lower() == 'erc20':
            TestWalletWithdraw.browser_address = ERC20 + self.hash
        elif self.protocol.lower() == 'solana':
            TestWalletWithdraw.browser_address = SOLANA + self.hash
        else:
            raise ValueError('尚未支持该链的链上信息获取')

    @pytest.mark.run(order=2)
    @allure.story("充值/提现 - 站内 - 小额自动审核")
    def test_assert_wallet_address(self):
        """
        根据数据库已有的钱包地址（除自己外），给任意两个人分别转账，然后断言
        STEP 先给自己增加资产
        STEP 获取收款方钱包地址
        STEP 生成在最小提币数量，和自动审核数量之间的随机提币金额
        # 自动审核门槛，没有暂不处理的订单，总提币金额要大于入金金额(充值 + 划入 - 提现 - 划出)，总的提币次数要小于平台设置的总次数
        站内转账不收取手续费
        STEP 断言资产和转账记录表
        :return:
        """
        # TODO 给发送方(自己)增加资产
        try:
            _sql = (f"INSERT INTO `superex_finance`.`spot_user_assets` (`user_id`, `currency`, `available`,"
                    f" `frozen`,`create_time`) "
                    f"VALUES ( {self.user_id}, '{self.currency}', {self.add_amount}, 0,'2024-01-01 00:00:00')")
            self.db.execute(_sql)
        except IntegrityError:
            _sql = (f"update superex_trade.spot_user_assets set available={self.add_amount},frozen=0 "
                    f"where currency='{self.currency}' and user_id={self.user_id}")
            self.db.execute(_sql)

        INFO.logger.info(f'已增加发送方资产：{self.add_amount}')

        # 获取数据库已有的钱包地址
        if self.is_web3j:
            wallet_list = SuperexFreeTrade.user_charge_address(
                protocol='WEB3J',
                user_id=self.receive_user_id
            )
        else:
            wallet_list = SuperexFreeTrade.user_charge_address(
                currency=self.currency,
                protocol=self.protocol,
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

        # todo 获取
        order_info = SuperexFreeTrade.user_currency_order(user_id=self.user_id, currency_chain_id=self.currency_id,
                                                          protocol=self.init_protocol, currency=self.currency,
                                                          from_address=self.charge_address,
                                                          to_address=self.receive_address,
                                                          amount=self.transfer_amount, total=self.transfer_amount,
                                                          type=12)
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
        SuperexFreeTrade.user_currency_order(user_id=self.user_id, currency_chain_id=self.currency_id,
                                             protocol=self.init_protocol, currency=self.currency,
                                             from_address=self.charge_address, to_address=self.receive_address,
                                             amount=self.transfer_amount, total=self.transfer_amount, type=12, status=2,
                                             _assert=True)
        """
        接收方
        """
        receive_available = Decimal(str(self.receive_available)) + Decimal(str(self.transfer_amount))
        SuperexFreeTrade.spot_user_assets(user_id=self.receive_user_id, currency=self.currency,
                                          available=str(receive_available), _assert=True)
        SuperexFreeTrade.user_currency_order(user_id=self.receive_user_id, currency_chain_id=self.currency_id,
                                             protocol=self.init_protocol, currency=self.currency,
                                             from_address=self.charge_address, to_address=self.receive_address,
                                             amount=self.transfer_amount, total=self.transfer_amount, type=11, status=2,
                                             _assert=True)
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
        admin_address_result = SuperexFreeTrade.admin_address(protocol=self.init_protocol, status=1, is_deleted=0)
        if len(admin_address_result) >= 1:
            admin_address = admin_address_result[0]['address']
        else:
            raise AssertionError('该链存在多个平台钱包地址，或者找不到任何钱包地址，请核实！')

        # 转账金额
        _transfer_amount = self.withdraw_min_amount

        INFO.logger.info('发起链上转账')
        self.send_withdraw(_transfer_amount, self.withdraw_address)
        INFO.logger.info('链上转账发起成功')

        """
        # 判断是否要充值Gas 或者直接使用平台钱包
        """
        if self.use_admin_wallet:
            # 使用平台钱包，无需充值Gas 无需轨迹
            pass
        else:
            # 使用用户钱包
            for item in self.use_wallet_list:
                pass



        # 获取订单信息
        order_info = SuperexFreeTrade.user_currency_order(user_id=self.user_id, currency_chain_id=self.currency_id,
                                                          protocol=self.init_protocol, currency=self.currency,
                                                          from_address=admin_address, to_address=self.withdraw_address,
                                                          amount=_transfer_amount, total=_transfer_amount, type=2,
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

        """
        断言发起转账后的信息
        """
        available = self.available - _transfer_amount
        # 到账金额
        _amount = _transfer_amount - _transfer_fee
        SuperexTrade.spot_user_assets(user_id=self.user_id, currency=self.currency, available=str(available),
                                      frozen=str(_transfer_amount), _assert=True)
        info = SuperexTrade.user_currency_order(user_id=self.user_id, currency_chain_id=self.currency_id,
                                                protocol=self.init_protocol, currency=self.currency,
                                                from_address=admin_address, to_address=self.withdraw_address,
                                                amount=_amount, fee=_transfer_fee, total=_transfer_amount, type=2,
                                                status=1, _assert=True)
        _hash = info[0]['tx_id']

        chain_config = SuperexTrade.currency_chain_config(protocol=self.init_protocol)
        if len(chain_config) == 1:
            # https://polygonscan.com/tx/${txId}
            base_url = chain_config[0]['transaction_url']
        else:
            raise ValueError(f'[{self.init_protocol}],找不到或找到多条链的信息，请核实')

        INFO.logger.error(f"【交易ID】{_hash}")
        INFO.logger.error(f"【FROM】{admin_address}")
        INFO.logger.error(f"【TO】{self.withdraw_address}")

        url = base_url.replace('${txId}', _hash)
        f = getattr(BlockchainBrowser(url), str(self.init_protocol).lower())()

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
        self.synchronous_height(height)

        """
        循环外做确认到账的断言
        """
        assert Decimal(str(value)) == _amount
        assert str(from_address).lower() == str(admin_address).lower()
        assert str(to_address).lower() == str(self.withdraw_address).lower()

        SuperexTrade.user_currency_order(user_id=self.user_id, currency_chain_id=self.currency_id,
                                         protocol=self.init_protocol, currency=self.currency,
                                         from_address=admin_address, to_address=self.withdraw_address, gas=gas,
                                         amount=_amount, fee=_transfer_fee, total=_transfer_amount, type=2,
                                         status=2, _assert=True)
        SuperexTrade.spot_user_assets(user_id=self.user_id, currency=self.currency, available=str(available),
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



if __name__ == '__main__':
    pass
