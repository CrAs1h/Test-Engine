from decimal import Decimal
from random import uniform
from time import sleep

import allure
import pytest
from pymysql.err import IntegrityError, OperationalError

from model.superex_free_trade import SuperexFreeTrade
from utils.context_function.time import TimeUtils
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
    # 2023
    user_id = 20221002
    # TODO 测试的币名
    currency = 'burn'
    # TODO 测试的链名字
    protocol = 'bep20'
    # todo 接受账户 USERID，一般不用修改，(请确保接受者的钱包已经创建)
    # test_engine_0001@gmail.com  20221021
    receive_user_id = 20221021
    receive_address = ''
    # todo 是否是燃烧币
    is_burns = False
    # todo 链上提币地址，该地址为测试钱包的地址，一般不用修改
    withdraw_address = '0x48c9d8e57bd216cca79fe5a299ca89b1efd89ea4'
    # 区块浏览器刷新频率
    refresh_time = 20
    # 扫块等待时间
    scan_block_time = 10
    # 执行时间
    now_time = TimeUtils().get_now_time()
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
    admin_wallet_id = ''
    receive_available = ''
    """
    币的基础信息
    """
    currency_id = None
    charge_min_amount = None
    withdraw_min_amount = None
    withdraw_max_amount = None
    auto_audit_amount = None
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
        TestWalletWithdraw.fee = currency['outflow_fee']
        TestWalletWithdraw.currency_address = currency['currency_address']

        # 确定生成小数的精度
        if str(self.withdraw_min_amount).find('E') > 0:
            transfer_amount_len = int(str(self.withdraw_min_amount).split('E')[1].replace('-', ''))
        else:
            transfer_amount_len = len(str(self.withdraw_min_amount).split('.')[1].split('1')[0]) + 1
        # 转账金额, 后续可以生成其他转账金额
        TestWalletWithdraw.transfer_amount = round(
            uniform(
                float(self.withdraw_min_amount),
                float(Decimal(self.withdraw_min_amount) * Decimal('15'))
            ),
            transfer_amount_len
        )
        TestWalletWithdraw.transfer_amount = 180
        if currency['inflow_type'] == 0:
            INFO.logger.error('请注意当前币种无法进行充值')

        if currency['outflow_type'] == 0:
            INFO.logger.error('请注意当前币种无法进行提币')

        # 获取接收方用户资产
        result = SuperexFreeTrade.spot_user_assets(user_id=self.receive_user_id, currency_id=self.currency_id)
        try:
            TestWalletWithdraw.receive_available = result[0]['available']
        except IndexError:
            TestWalletWithdraw.receive_available = Decimal('0')

        # 获取平台钱包钱包信息
        TestWalletWithdraw.admin_wallet_id = SuperexFreeTrade.admin_address(protocol=self.protocol, status=1)[0]['id']
        # 保存平台TOKEN 的余额
        TestWalletWithdraw.admin_wallet_token = self.get_platform(self.admin_wallet_id, self.currency_id)
        # 保存平台主链币的余额
        TestWalletWithdraw.admin_wallet_main = self.get_platform(self.admin_wallet_id, self.currency_main_id)
        INFO.logger.warning(f"平台钱包目前主链币余额：{self.admin_wallet_main}")
        INFO.logger.warning(f"平台钱包目前代币余额：{self.admin_wallet_token}")

        # 判断是否需要归集 改成 获取钱包池的数据
        all_wallet = SuperexFreeTrade.wallet_address_assets(currency_id=self.currency_id, order_by='available desc',
                                                            user_id='<> 0')

        # 有单个钱包够的情况
        wallet_result = SuperexFreeTrade.wallet_address_assets(available=f">={self.transfer_amount}",
                                                               currency_id=self.currency_id,
                                                               user_id='<> 0',
                                                               order_by='available asc')
        if len(wallet_result) > 0:
            # 使用单个用户钱包的情况
            temp = dict()
            temp['user_id'] = wallet_result[0]['user_id']
            temp['address'] = wallet_result[0]['address']
            temp['available'] = wallet_result[0]['available']
            temp['frozen'] = wallet_result[0]['frozen']
            TestWalletWithdraw.use_wallet_list[wallet_result[0]['id']] = temp
            INFO.logger.error(f'使用一个钱包地址就可以完成提现:{self.use_wallet_list}')
        elif self.transfer_amount <= Decimal(self.admin_wallet_token):
            # 使用平台钱包的情况
            TestWalletWithdraw.use_admin_wallet = True
            INFO.logger.error(f'需要使用平台钱包地址转出')
        else:
            # 使用单个钱包的情况
            # 所有钱包的可用金额
            all_wallet_available = 0

            for wallet_item in all_wallet:
                # 可用金额 = 总金额 - 冻结
                available = wallet_item['available'] - wallet_item['frozen']
                all_wallet_available += available

                temp = dict()
                temp['user_id'] = wallet_item['user_id']
                temp['address'] = wallet_item['address']
                temp['available'] = wallet_item['available']
                temp['frozen'] = wallet_item['frozen']
                TestWalletWithdraw.use_wallet_list[wallet_item['id']] = temp

                if self.transfer_amount <= all_wallet_available:
                    # 用户钱包之和够
                    TestWalletWithdraw.is_collection = True
                    INFO.logger.info(f'归集要使用【{len(self.use_wallet_list)}】个钱包')
                    INFO.logger.info(f'归集要使用的钱包信息：{self.use_wallet_list}')
                    break
            INFO.logger.error(f'需要使用多个钱包地址才能完成提现:{self.use_wallet_list}')

        # 判断是否是WEB3J地址
        if self.protocol in ['BEP20, ERC20', 'bep20', 'erc20']:
            self.is_web3j = True
        else:
            self.is_web3j = False

        # 确认用什么区块浏览器查询交易信息
        if self.protocol.lower() == 'bep20':
            TestWalletWithdraw.browser_address = BEP20_TX
        elif self.protocol.lower() == 'erc20':
            TestWalletWithdraw.browser_address = ERC20_TX
        elif self.protocol.lower() == 'solana':
            TestWalletWithdraw.browser_address = SOLANA_TX
        else:
            raise ValueError('尚未支持该链的链上信息获取')

    def setup(self):
        # 给发送方(自己)增加资产
        try:
            _sql = (f"update superex_free_trade.spot_user_assets set available={self.add_amount},frozen=0 "
                    f"where currency_id='{self.currency_id}' and user_id={self.user_id}")
            MysqlDB().execute(_sql)

        except IntegrityError or OperationalError:
            sleep(3)
            _sql = (f"INSERT INTO `superex_free_trade`.`spot_user_assets` (`user_id`, `currency`,`protocol`,"
                    f"`currency_address`,`currency_id`, `available`,`frozen`,`create_time`) "
                    f"VALUES ( {self.user_id}, '{self.currency}','{self.protocol}', '{self.currency_address}',"
                    f"'{self.currency_id}',{self.add_amount}, 0,'2024-01-01 00:00:00')")
            MysqlDB().execute(_sql)

        # 增加 USDT 资产
        try:
            _sql = (f"update superex_free_trade.spot_user_assets set available={self.add_amount},frozen=0 "
                    f"where currency='usdt' and user_id={self.user_id}")
            MysqlDB().execute(_sql)

        except IntegrityError:
            sleep(3)
            _sql = (f"INSERT INTO `superex_free_trade`.`spot_user_assets` (`user_id`, `currency`,`protocol`,"
                    f"`currency_address`,`currency_id`, `available`,`frozen`,`create_time`) "
                    f"VALUES ( {self.user_id}, 'usdt','1', '1','1',{self.add_amount}, 0,'2024-01-01 00:00:00')")
            MysqlDB().execute(_sql)
        INFO.logger.info(f'已增加发送方资产：{self.add_amount}')

    @pytest.mark.skip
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
                protocol="WEB3J",
                user_id=self.receive_user_id
            )
        else:
            wallet_list = SuperexFreeTrade.user_charge_address(
                # todo 是否一个链只有一个钱包
                # currency=self.currency,
                protocol=f"{self.protocol}",
                user_id=self.receive_user_id
            )

        if len(wallet_list) != 1:
            raise ValueError(f"接收者用户ID：{self.receive_user_id},找不到对应的钱包地址")
        else:
            TestWalletWithdraw.receive_address = wallet_list[0]['address']
            INFO.logger.info(f'接收者ID:{self.receive_user_id}, 钱包地址：{self.receive_address}')

        INFO.logger.info('发起站内转账')
        self.send_withdraw(self.transfer_amount)
        INFO.logger.info('站内转账发起成功')

        # todo 获取订单信息
        order_info = SuperexFreeTrade.internal_transfer_order(user_id=self.user_id, currency_id=self.currency_id,
                                                              from_user_id=self.user_id, account_type=1,
                                                              account=self.receive_user_id,
                                                              account_user_id=self.receive_user_id,
                                                              currency=self.currency, protocol=self.protocol,
                                                              currency_address=self.currency_address,
                                                              amount=self.transfer_amount, fee=0,
                                                              total=self.transfer_amount,
                                                              type=2, status=1)
        if len(order_info) == 1:
            status = order_info[0]['status']
            _id = order_info[0]['id']
            # 意味要走审核，否则就是提现成功，走断言
            if status == 1:
                result = HttpRequest.post(f'/manager/v3/free/confirm-withdraw/{_id}', client='admin', verify=False)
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
        SuperexFreeTrade.internal_transfer_order(user_id=self.user_id, currency_id=self.currency_id,
                                                 from_user_id=self.user_id, account_type=1,
                                                 account=self.receive_user_id,
                                                 account_user_id=self.receive_user_id,
                                                 currency=self.currency, protocol=self.protocol,
                                                 currency_address=self.currency_address,
                                                 amount=self.transfer_amount, fee=0,
                                                 total=self.transfer_amount,
                                                 type=2, status=2, create_time=f">'{self.now_time}'", _assert=True)
        """
        接收方
        """
        available = Decimal(str(self.receive_available)) + Decimal(str(self.transfer_amount))
        SuperexFreeTrade.spot_user_assets(user_id=self.receive_user_id, currency=self.currency,
                                          available=str(available), _assert=True)
        SuperexFreeTrade.internal_transfer_order(user_id=self.receive_user_id, currency_id=self.currency_id,
                                                 from_user_id=self.user_id, account_type=1,
                                                 account=self.receive_user_id,
                                                 account_user_id=self.receive_user_id,
                                                 currency=self.currency, protocol=self.protocol,
                                                 currency_address=self.currency_address,
                                                 amount=self.transfer_amount, fee=0,
                                                 total=self.transfer_amount,
                                                 type=1, status=2, create_time=f">'{self.now_time}'", _assert=True)
        # 标记通过，让链上转账开始执行
        TestWalletWithdraw.inner_transfer_success = True
        TestWalletWithdraw.available = send_available

    # @pytest.mark.skip
    @pytest.mark.run(order=3)
    @allure.story("提现 - 链上")
    def test_transfer_in_blockchain(self):
        # 如果站内转账的测试用例执行失败，那么将不执行链上转账
        # if not self.inner_transfer_success:
        #     return

        # 获取平台钱包地址
        admin_address_result = SuperexFreeTrade.admin_address(protocol=self.protocol, status=1, is_deleted=0)
        if len(admin_address_result) >= 1:
            TestWalletWithdraw.admin_address = admin_address_result[0]['address']
        else:
            raise AssertionError('该链存在多个平台钱包地址，或者找不到任何钱包地址，请核实！')
        # 获取平台的提币钱包地址
        platform_address = SuperexFreeTrade.admin_address(protocol=self.protocol, status=1, is_deleted=0)[0]['address']
        # platform_address = SuperexFreeTrade.wallet_address_assets(user_id=0, protocol=self.protocol)[0]['address']

        INFO.logger.info('发起链上转账')
        self.send_withdraw(self.transfer_amount, self.withdraw_address)
        INFO.logger.info('链上转账发起成功')

        # 当前代币
        SuperexFreeTrade.spot_user_assets(user_id=self.user_id, currency_id=self.currency_id,
                                          available=self.add_amount - self.transfer_amount,
                                          frozen=self.transfer_amount, _assert=True)
        # USDT
        SuperexFreeTrade.spot_user_assets(user_id=self.user_id, currency_id=1,
                                          available=self.add_amount - self.fee,
                                          frozen=self.fee, _assert=True)
        # 获取订单信息
        order_info = SuperexFreeTrade.chain_transfer_order(user_id=self.user_id, currency_id=self.currency_id,
                                                           protocol=self.protocol, currency=self.currency,
                                                           currency_address=self.currency_address,
                                                           from_address=platform_address,
                                                           to_address=self.withdraw_address,
                                                           amount=self.transfer_amount,
                                                           total=self.transfer_amount,
                                                           type=2,
                                                           status='<> 2')
        if len(order_info) == 1:
            status = order_info[0]['status']
            _id = order_info[0]['id']
            # 意味要走审核，否则就是提现成功，走断言
            if status == 0:
                result = HttpRequest.post(f'/manager/v3/free/confirm/{_id}', client='admin', verify=False)
                INFO.logger.error(result['msg'])
        else:
            raise AssertionError(f"查询提现订单时断言错误，当前订单为[{len(order_info)}]")

        """
        # 判断是否要充值Gas 或者直接使用平台钱包
        """
        if self.use_admin_wallet:
            # 使用平台钱包，无需充值Gas 无需归集
            self.admin_assert()
        else:
            if self.is_collection:
                # 使用用户钱包(多个钱包，需要归集)
                self.more_user_assert()
            else:
                # 单个钱包直接充值GAS 不需要归集
                self.one_user_assert()

    def more_user_assert(self):
        """
        STEP 1 断言GAS充值订单
        """
        all_gas = Decimal('0')
        # 归集的金额总和
        merge_available = Decimal('0')
        for wallet_id, wallet_info in self.use_wallet_list.items():
            # 转出的地址
            transfer_address = self.use_wallet_list[wallet_id]['address']
            # 断言充值Gas订单是否生成,这边可能查询出多条记录我们使用最后一条
            order_info = SuperexFreeTrade.chain_transfer_order(user_id=0, currency_id=self.currency_main_id,
                                                               protocol=self.protocol,
                                                               from_address=self.admin_address,
                                                               to_address=transfer_address,
                                                               type=3, order_by='id desc')
            # 开始充值Gas
            charge_hash = order_info[0]['tx_id']
            # 主链币浏览器
            url = self.browser_address + charge_hash
            f_main = getattr(BlockchainBrowser(url), str(self.protocol).lower() + '_main')()
            INFO.logger.error(f"Gas充值区块浏览地址：{url}")
            while True:
                # 循环内做确认中的状态断言
                transactions = next(f_main)
                g_value = transactions.value
                g_gas = transactions.gas
                g_from_address = transactions.from_address
                g_to_address = transactions.to_address
                g_height = transactions.height
                if transactions.status:
                    break

                sleep(self.refresh_time)

            # 等待系统同步
            INFO.logger.info('【Gas充值】链上订单状态发生变更')
            self.synchronous_height(g_height)

            # 断言GAS订单是否完成
            o = SuperexFreeTrade.chain_transfer_order(user_id=0, currency_id=self.currency_main_id,
                                                      protocol=self.protocol,
                                                      from_address=self.admin_address,
                                                      to_address=transfer_address,
                                                      amount=str(g_value), gas=str(g_gas), type=3, status=2)
            assert len(o) >= 1

            # 断言归集订单转账是否成功
            SuperexFreeTrade.chain_transfer_order(user_id=wallet_info['user_id'], currency_id=self.currency_id,
                                                  protocol=self.protocol, currency=self.currency,
                                                  currency_address=self.currency_address,
                                                  from_address=wallet_info['address'],
                                                  to_address=self.admin_address,
                                                  amount=wallet_info['available'], total=wallet_info['available'],
                                                  type=4, status=2)
            all_gas += Decimal(g_value)
            merge_available += wallet_info['available']

        INFO.logger.warning(f'一共充值GAS: {all_gas}')
        INFO.logger.info('已经完成所有链上Gas充值')

        # 断言钱包账户是否转出了那么多主链币
        assert Decimal(self.admin_wallet_main) - all_gas, self.get_platform(self.admin_wallet_id, self.currency_main_id)

        """
        接下来开始最后的转账断言
        """
        # Gas充值完成后是否完成最后的转账
        order_info = SuperexFreeTrade.chain_transfer_order(user_id=self.user_id, currency_id=self.currency_id,
                                                           protocol=self.protocol, currency=self.currency,
                                                           currency_address=self.currency_address,
                                                           from_address=self.admin_address,
                                                           to_address=self.withdraw_address,
                                                           amount=self.transfer_amount, total=self.transfer_amount,
                                                           # todo 跳过 gas=g_value,
                                                           type=2)
        charge_hash = order_info[0]['tx_id']
        # 最终转账
        url = self.browser_address + charge_hash
        INFO.logger.error(f"最终转账区块浏览地址：{url}")
        # 主链币浏览器
        f_main = getattr(BlockchainBrowser(url), str(self.protocol).lower())(self.is_burns)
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

            sleep(2)
        # 等待系统同步
        INFO.logger.info('【转账】链上订单状态发生变更')
        self.synchronous_height(height)
        SuperexFreeTrade.chain_transfer_order(user_id=self.user_id, currency_id=self.currency_id,
                                              protocol=self.protocol, currency=self.currency,
                                              currency_address=self.currency_address,
                                              from_address=from_address,
                                              to_address=to_address,
                                              amount=self.transfer_amount, total=self.transfer_amount,
                                              gas=gas,
                                              type=2,
                                              status='<> 2')
        # 断言用户钱包资产
        for wallet_id, wallet_info in self.use_wallet_list.items():
            SuperexFreeTrade.wallet_address_assets(
                id=wallet_id,
                available=0
            )

        # 断言平台钱包资产
        SuperexFreeTrade.wallet_address_assets(
            id=self.admin_wallet_id,
            available=self.admin_wallet_token + merge_available - self.transfer_amount
        )

    def one_user_assert(self):
        """
        STEP 1 断言GAS充值订单
        """
        # 钱包ID
        wallet_id = next(iter(self.use_wallet_list.keys()))
        # 转出的地址
        transfer_address = self.use_wallet_list[wallet_id]['address']
        # 断言充值Gas订单是否生成,这边可能查询出多条记录我们使用最后一条
        order_info = SuperexFreeTrade.chain_transfer_order(user_id=0, currency_id=self.currency_main_id,
                                                           protocol=self.protocol,
                                                           from_address=self.admin_address,
                                                           to_address=transfer_address,
                                                           type=3, order_by='id desc')
        # 开始充值Gas
        charge_hash = order_info[0]['tx_id']
        # 主链币浏览器
        url = self.browser_address + charge_hash
        f_main = getattr(BlockchainBrowser(url), str(self.protocol).lower() + '_main')()
        INFO.logger.error(f"Gas充值区块浏览地址：{url}")
        while True:
            # 循环内做确认中的状态断言
            transactions = next(f_main)
            g_value = transactions.value
            g_gas = transactions.gas
            g_from_address = transactions.from_address
            g_to_address = transactions.to_address
            g_height = transactions.height
            if transactions.status:
                break

            sleep(self.refresh_time)

        # 等待系统同步
        INFO.logger.info('【Gas充值】链上订单状态发生变更')
        self.synchronous_height(g_height)
        # 断言GAS订单是否完成
        o = SuperexFreeTrade.chain_transfer_order(user_id=0, currency_id=self.currency_main_id,
                                                  protocol=self.protocol,
                                                  from_address=self.admin_address,
                                                  to_address=transfer_address,
                                                  amount=str(g_value), gas=str(g_gas), type=3, status=2)
        assert len(o) >= 1
        # 断言钱包账户是否转出了那么多主链币
        assert Decimal(self.admin_wallet_main) - Decimal(g_value) + Decimal(g_gas), self.get_platform(
            self.admin_wallet_id,
            self.currency_main_id)

        """
        接下来开始最后的转账断言
        """
        sleep(2)
        # Gas充值完成后是否完成最后的转账
        order_info = SuperexFreeTrade.chain_transfer_order(user_id=self.user_id, currency_id=self.currency_id,
                                                           protocol=self.protocol, currency=self.currency,
                                                           currency_address=self.currency_address,
                                                           from_address=transfer_address,
                                                           to_address=self.withdraw_address,
                                                           amount=self.transfer_amount, total=self.transfer_amount,
                                                           # todo 跳过 gas=g_value,
                                                           type=2)
        # 开始充值Gas
        charge_hash = order_info[0]['tx_id']
        # 最终转账
        url = self.browser_address + charge_hash
        INFO.logger.error(f"最终转账区块浏览地址：{url}")
        # 主链币浏览器
        f_main = getattr(BlockchainBrowser(url), str(self.protocol).lower())(self.is_burns)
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
        INFO.logger.info('【转账】链上订单状态发生变更')
        self.synchronous_height(height)
        SuperexFreeTrade.chain_transfer_order(user_id=self.user_id, currency_id=self.currency_id,
                                              protocol=self.protocol, currency=self.currency,
                                              currency_address=self.currency_address,
                                              from_address=from_address,
                                              to_address=to_address,
                                              amount=self.transfer_amount, total=self.transfer_amount,
                                              gas=gas,
                                              type=2,
                                              status='<> 2')
        # 断言钱包资产
        SuperexFreeTrade.wallet_address_assets(
            id=wallet_id,
            available=self.use_wallet_list[wallet_id]['available']
        )

    def admin_assert(self):
        order_info = SuperexFreeTrade.chain_transfer_order(user_id=self.user_id, currency_id=self.currency_id,
                                                           protocol=self.protocol, currency=self.currency,
                                                           currency_address=self.currency_address,
                                                           from_address=self.admin_address,
                                                           to_address=self.withdraw_address,
                                                           # amount=self.transfer_amount,
                                                           total=self.transfer_amount,
                                                           type=2)
        url = self.browser_address + order_info[0]['tx_id']
        INFO.logger.error(f"最终转账区块浏览地址：{url}")
        f = getattr(BlockchainBrowser(url), str(self.protocol).lower())(is_burns=self.is_burns)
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
        assert str(from_address).lower() == str(self.admin_address).lower()
        assert str(to_address).lower() == str(self.withdraw_address).lower()

        SuperexFreeTrade.chain_transfer_order(user_id=self.user_id, currency_id=self.currency_id,
                                              protocol=self.protocol, currency=self.currency,
                                              currency_address=self.currency_address,
                                              from_address=self.admin_address,
                                              to_address=to_address,
                                              # amount=value,
                                              total=self.transfer_amount,
                                              gas=gas,
                                              type=2,
                                              status='2', _assert=True)

        # 断言用户资产
        # token
        SuperexFreeTrade.spot_user_assets(user_id=self.user_id, currency=self.currency,
                                          available=str(self.add_amount - self.transfer_amount),
                                          frozen=str(0), _assert=True)
        # usdt
        SuperexFreeTrade.spot_user_assets(user_id=self.user_id, currency='usdt',
                                          available=str(self.add_amount - self.fee),
                                          frozen=str(0), _assert=True)
        # 断言钱包资产
        SuperexFreeTrade.wallet_address_assets(
            id=self.admin_wallet_id,
            available=Decimal(self.admin_wallet_token) - Decimal(str(self.transfer_amount))
        )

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

    def send_withdraw(self, transfer_amount, address=''):
        # todo 往 REDIS 写入验证码
        self.r.set_string('user:validateCode:1-85939595949', 111111)
        self.r.set_string('user:validateCode:linlvfei2008@gmail.com', 111111)

        # 组装请求
        data = dict()
        if address:
            data['address'] = address
            data['num'] = str(transfer_amount)
        else:
            data['account'] = self.receive_user_id
            data['accountType'] = 1
            data['areaCode'] = ''
            data['currencyId'] = self.currency_id
            data['amount'] = str(transfer_amount)
        data['mailCode'] = '111111'
        data['phoneCode'] = '111111'

        if address:
            result = HttpRequest.post(url=f'/free-spot-wallet/v3/user-wallet/withdraw/{self.currency_id}',
                                      params=data, client='app', verify=False)
        else:
            result = HttpRequest.post(url=f'/free-spot-wallet/v3/internal-order/withdraw', params=data, client='app',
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
        result = HttpRequest.post(url=f'/manager/v3/free/private/balances', data=params_balances, client='admin',
                                  verify=False)
        balance = result['data'][str(currency_id)]
        return balance


if __name__ == '__main__':
    pass
