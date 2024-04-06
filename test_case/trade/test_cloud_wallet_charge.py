# _*_ coding: utf-8 _*_
# Time:     2024/1/2 9:46
# Author:   Otter.Lin
# Describe:
from time import sleep
from decimal import Decimal

import allure

from common.setting import ensure_path_sep
from model.superex_trade import SuperexTrade
from utils.database.mysql_control import MysqlDB
from utils.database.redis import RedisHandler
from utils.requests_tools.request_control import HttpRequest
from utils.logging.log_decorator import INFO
from utils.read_files_tools.yaml_control import GetYamlData
from utils.context_function.time import TimeUtils
from utils.context_function.calculate import Calculate
from utils.selenium.blockchina_browser import BlockchainBrowser

"""
测试内容：
* 链上充值（包含归集以及代币充值GAS的测试流程）
* 测试成功后会删除该用户的所有充值、归集、GAS充值订单

注意事项：
* 【必读！！！】测试币的所有配置都使用【后台】的【默认配置】进行充提操作
* 测试前请检查所有 【TODO】 内容
* 本脚本只在测试环境运行
"""


@allure.epic("现货")
@allure.feature("云钱包")
@allure.severity("normal")
class TestCloudWallet:
    # TODO 交易哈希
    hash = '62RMFeEMeavD6r6TN7KuhsTyQnDFoyFEUSNY9U15nVFcW6Xc1Gtfircv5VB1csggkegLVuWE25gE7Hf6mnazw6Lj'
    # TODO 测试的币名(一定要注意大小写)
    currency = 'bonk'
    # TODO 是否是代币
    is_token = True
    # TODO 测试的链名字
    protocol = 'SOLANA'
    # TODO 如果该值大于0则需要测试归集，归集的最小数量，通常转入金额是他的 1.5倍，且大于最小充值金额
    collection_min_amount = Decimal('0.00063')
    # TODO 用户ID
    user_id = 20220957
    # TODO 浏览器刷新频率
    refresh_time = 20
    # TODO 等待扫块的定时同步订单状态，如果无法手动同步高度则时间为 * 20
    scan_block_time = 10

    # 充值地址
    charge_address = None
    # 原始链（无需配置自动赋值记录）
    init_protocol = None
    # 区块浏览器交易链接  https://polygonscan.com/tx/${txId}
    base_url = ''
    # 测试用例是否执行通过，如果执行失败会删除充值记录，方便后续继续执行
    test_case_passed = False
    # 主链币的信息
    main_currency_name = None
    main_currency_id = None
    # 平台账户信息
    platform_wallet_address = None
    platform_wallet_id = None
    """
    币的基础信息
    """
    currency_id = None
    charge_min_amount = None
    withdraw_min_amount = None
    withdraw_max_amount = None
    auto_audit_amount = None
    currency_digit = None
    init_currency_digit = None
    modify_id = None

    db = MysqlDB()
    r = RedisHandler()

    def setup_class(self):
        """
        保存一些基础信息
        :return:
        """
        # 获取币种当前信息
        INFO.logger.info(f"当前测试的币种：【{self.currency}】，使用的链：【{self.protocol}】")
        try:
            currency = SuperexTrade.currency_chain(currency=self.currency, protocol=self.protocol)[0]
            TestCloudWallet.modify_id = currency['id']
        except IndexError:
            raise IndexError('没有找到相对应的币或者链，请先配置 SuperexTrade.currency_chain')

        # 保存一些基础信息
        TestCloudWallet.init_protocol = self.protocol
        TestCloudWallet.currency_id = currency['id']
        TestCloudWallet.charge_min_amount = currency['inflow_min']
        TestCloudWallet.withdraw_min_amount = currency['outflow_min']
        TestCloudWallet.withdraw_max_amount = currency['outflow_max']
        TestCloudWallet.auto_audit_amount = currency['outflow_automatic']
        TestCloudWallet.currency_digit = currency['currency_digit']

        # 根据是否要归集设置最小充币数量
        if self.collection_min_amount > 0:
            INFO.logger.error(f'该币需要归集请确定，充值金额满足最低归集金额【{TestCloudWallet.collection_min_amount}】')
        else:
            INFO.logger.error(f'该币不需要归集。')

        # 如果是代币获取主链币名称 和 ID
        if self.is_token:
            config_result = SuperexTrade.currency_chain_config(protocol=self.init_protocol)
            TestCloudWallet.main_currency_name = config_result[0]['main_currency']

            chain_result = SuperexTrade.currency_chain(currency=self.main_currency_name, protocol=self.init_protocol)
            TestCloudWallet.main_currency_id = chain_result[0]['id']

        # 获取所有链的配置
        currency_list = GetYamlData(ensure_path_sep("\\common\\currency.yaml")).get_yaml_data()
        for c in currency_list:
            if str(c).lower() == self.protocol.lower():
                TestCloudWallet.protocol = 'WEB3J'
                break
        INFO.logger.info(f"实际使用的链：【{self.protocol}】\n")

        # 获取钱包地址
        INFO.logger.info('请求获取钱包充值地址')
        HttpRequest.post(url=f'/wallet/user-wallet-address/recharge-address/{self.currency_id}', client='app',
                         verify=False)
        sleep(1)

        if self.protocol == 'WEB3J':
            data_result = SuperexTrade.user_charge_address(
                protocol=f'{self.protocol}',
                user_id=f'{self.user_id}'
            )
        else:
            data_result = SuperexTrade.user_charge_address(
                currency=f'{self.currency}',
                protocol=f'{self.protocol}',
                user_id=f'{self.user_id}'
            )

        if len(data_result) == 1:
            TestCloudWallet.charge_address = data_result[0]['address']
        else:
            raise AssertionError('在查询钱包地址时，没有发现地址或者出现多个钱包地址')

        if currency['inflow_type'] == 0:
            INFO.logger.error('请注意当前币种无法进行充值')

        if currency['outflow_type'] == 0:
            INFO.logger.error('请注意当前币种无法进行提币')

        if currency['status'] == 0:
            INFO.logger.error('请注意当前币种已经禁用')

        chain_config = SuperexTrade.currency_chain_config(protocol=self.init_protocol)
        if len(chain_config) == 1:
            # 获取区块浏览器地址
            # https://polygonscan.com/tx/${txId}
            TestCloudWallet.base_url = chain_config[0]['transaction_url']
        else:
            raise ValueError(f'[{self.init_protocol}] 找不到或找到多条链的信息，请核实')

    def test_online_charge(self):
        """
        主链币和代币的区别，如果是代币充值那么归集的时候需要充值GAS，如果主链币不足就会充值GAS，如果充足则不充值GAS直接归集
        :return:
        """
        INFO.logger.error(f"【充值地址】{self.charge_address}")
        INFO.logger.error(f"【最小充币数量】{self.charge_min_amount}")
        INFO.logger.error(f"【最小归集数量】{self.collection_min_amount}")
        INFO.logger.error(f"【交易ID】{self.hash}")

        url = self.base_url.replace('${txId}', self.hash)
        INFO.logger.info(f'充值区块浏览器连接：{url}')
        c = BlockchainBrowser(url)
        f = getattr(c, str(self.init_protocol).lower())(self.is_token)

        while True:
            # 循环内做确认中的状态断言
            transactions = next(f)
            value = Decimal(str(transactions.value))
            gas = transactions.gas
            from_address = transactions.from_address
            to_address = transactions.to_address
            height = transactions.height

            if transactions.status:
                break

            sleep(self.refresh_time)

        c.__del__()
        INFO.logger.warning('链上订单状态发生变更')
        # 等待扫块的定时同步订单状态，这边使用最长的等待时间
        self.synchronous_height(height)

        # 归集最低金额提示验证
        if value < self.collection_min_amount:
            INFO.logger.error(f"充值数量【{value}】可能不满足归集的最低充值数量【{self.charge_min_amount}】")

        # 循环外做确认到账的断言
        # 断言充值订单
        result = SuperexTrade.user_currency_order(user_id=self.user_id, currency_chain_id=self.currency_id,
                                                  protocol=self.init_protocol, currency=self.currency,
                                                  from_address=from_address, to_address=to_address, tx_id=self.hash,
                                                  amount=value, gas=gas, total=value, type=1, status=2, _assert=True)
        update_time = result[0]['update_time']
        end_time = TimeUtils.calculate_time(update_time, time_format='s', seconds=10)
        # 断言资金记录是否增加对应资产（充值成功 +10s）
        SuperexTrade.spot_finance_record(user_id=self.user_id, currency=self.currency, operation=7, amount=value,
                                         status=1, create_time=f"between '{update_time}' and '{end_time}'")
        # 打印交易历史
        INFO.logger.error(f"【链上交易信息】{transactions.__dict__}")

        """
        如果需要归集继续走下面的断言
        """
        # 断言生成归集订单
        if self.collection_min_amount > 0:
            self.assert_collection(value)

    def assert_collection(self, charge_value):
        """
        归集订单断言
        :param charge_value:充值金额
        :return:
        """
        # 如果是代币那么就要充值GAS，生成归集单的时候状态为5
        if self.is_token:
            status = 5
        else:
            # 正常归集单为 4
            status = 4
        # 断言是否生成【归集】订单
        SuperexTrade.user_currency_order(user_id=self.user_id, currency_chain_id=self.currency_id,
                                         protocol=self.init_protocol, currency=self.currency,
                                         from_address=self.charge_address, to_address='', tx_id='',
                                         amount=charge_value, gas=0, total=charge_value, type=4, status=status,
                                         _assert=True)

        # 查询平台钱包地址
        admin_result = SuperexTrade.admin_address(protocol=self.init_protocol, is_platform=1, group_id=1)
        if len(admin_result) == 1:
            TestCloudWallet.platform_wallet_address = admin_result[0]['address']
            TestCloudWallet.platform_wallet_id = admin_result[0]['id']
        else:
            raise ValueError('在查询平台钱包地址的时候：没有发现钱包地址、或者存在多个钱包地址')

        # 获取平台在归集前的钱包余额
        platform_before_balance = self.get_platform(self.platform_wallet_id, self.currency)

        """
        【代币】请求、断言充值GAS流程
        """
        if self.is_token:
            self.assert_charge_gas()
            # 断言是否生成【归集】订单
            SuperexTrade.user_currency_order(user_id=self.user_id, currency_chain_id=self.currency_id,
                                             protocol=self.init_protocol, currency=self.currency,
                                             from_address=self.charge_address, to_address='', tx_id='',
                                             amount=charge_value, gas=0, total=charge_value, type=4, status=4,
                                             _assert=True)

        # 组装【归集】请求参数
        params = dict()
        params['protocol'] = self.init_protocol
        params['isToken'] = self.is_token
        params['collectType'] = 1

        # 请求归集
        INFO.logger.info('请求后台进行归集')
        HttpRequest.post(url=f'/manager/wallet-order/collect', data=params, client='admin', verify=False)
        sleep(2)

        # 断言归集订单是否广播出去生成交易 hash
        collect_order = SuperexTrade.user_currency_order(user_id=self.user_id, currency_chain_id=self.currency_id,
                                                         protocol=self.init_protocol, currency=self.currency,
                                                         from_address=self.charge_address,
                                                         to_address=self.platform_wallet_address, total=charge_value,
                                                         type=4, status=1, _assert=True)
        collect_hash = collect_order[0]['tx_id']
        collect_amount = collect_order[0]['amount']
        # collect_gas = collect_order[0]['gas']

        # 使用归集订单的hash
        url = self.base_url.replace('${txId}', collect_hash)
        INFO.logger.info(f'归集区块浏览器连接：{url}')
        c = BlockchainBrowser(url)
        f = getattr(c, str(self.init_protocol).lower())(self.is_token)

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
        # 关闭浏览器
        c.__del__()
        # 等待系统同步
        INFO.logger.warning('链上订单状态发生变更')
        self.synchronous_height(height)

        # 断言归集订单是否成功
        SuperexTrade.user_currency_order(user_id=self.user_id, currency_chain_id=self.currency_id,
                                         protocol=self.init_protocol, currency=self.currency,
                                         from_address=from_address, to_address=to_address, tx_id=collect_hash,
                                         amount=value, gas=gas, total=charge_value, type=4, status=2, _assert=True)

        platform_after_balance = self.get_platform(self.platform_wallet_id, self.currency)

        difference_value = Decimal(platform_after_balance) - Decimal(platform_before_balance)
        INFO.logger.warning('')
        INFO.logger.warning(f"平台钱包归集前的余额：{platform_before_balance}")
        INFO.logger.warning(f"平台钱包归集后的余额：{platform_after_balance}")
        INFO.logger.warning(f"平台钱包本次操作差值：{difference_value}")

        # 断言增加的金额是否是转账金额 (不包含GAS)
        assert difference_value == (Decimal(charge_value) - Decimal(gas)), '断言增加的金额是否是转账金额'
        # 断言是否全部转出
        assert Decimal(charge_value) == (Decimal(collect_amount) + Decimal(gas)), '断言是否全部转出'

        INFO.logger.info('测试通过！')
        TestCloudWallet.test_case_passed = True

    def assert_charge_gas(self):
        """
        断言充值GAS流程
        :return:
        """
        # 获取平台在归集前的钱包余额
        platform_before_balance = self.get_platform(self.platform_wallet_id, self.main_currency_name)

        # 组装【充值GAS】请求参数
        params = dict()
        params['protocol'] = self.init_protocol
        params['isToken'] = self.is_token
        params['collectType'] = 2

        # 请求归集
        INFO.logger.info('')
        INFO.logger.info('请求后台进行充值GAS操作')
        HttpRequest.post(url=f'/manager/wallet-order/collect', data=params, client='admin', verify=False)
        sleep(2)

        # 断言充值GAS订单是否生成广播【注意这里的USERID 是 0】
        gas_order = SuperexTrade.user_currency_order(user_id=0, currency_chain_id=self.main_currency_id,
                                                     protocol=self.init_protocol, currency=self.main_currency_name,
                                                     from_address=self.platform_wallet_address,
                                                     to_address=self.charge_address, type=3, status=1, _assert=True)
        gas_hash = gas_order[0]['tx_id']

        # 使用【充值】订单的hash
        url = self.base_url.replace('${txId}', gas_hash)
        INFO.logger.info(f'充值GAS区块浏览器连接：{url}')
        c = BlockchainBrowser(url)
        f = getattr(c, str(self.init_protocol).lower())(is_token=False)

        while True:
            # 循环内做确认中的状态断言
            transactions = next(f)
            value = transactions.value
            gas = transactions.gas
            from_address = transactions.from_address
            to_address = transactions.to_address

            if transactions.status:
                break

            sleep(self.refresh_time)

        # 关闭浏览器
        c.__del__()
        # 等待系统同步
        INFO.logger.warning('链上订单状态发生变更')
        sleep(self.scan_block_time)

        # 断言充值GAS订单是否成功 【注意这里的USERID 是 0】
        total = Decimal(value) + Decimal(gas)
        SuperexTrade.user_currency_order(user_id=0, currency_chain_id=self.main_currency_id,
                                         protocol=self.init_protocol, currency=self.main_currency_name,
                                         from_address=from_address, to_address=to_address, tx_id=gas_hash,
                                         amount=value, gas=gas, total=str(total), type=3, status=2, _assert=True)

        INFO.logger.info('链上GAS充值断言成功')
        # 主链币 获取钱包余额
        platform_after_balance = self.get_platform(self.platform_wallet_id, self.main_currency_name)
        # 差值计算
        difference_value = Decimal(platform_before_balance) - Decimal(platform_after_balance)
        INFO.logger.warning('')
        INFO.logger.warning(f"平台钱包主链币充值GAS前的余额：{platform_before_balance}")
        INFO.logger.warning(f"平台钱包主链币充值GAS后的余额：{platform_after_balance}")
        INFO.logger.warning(f"平台钱包主链币充值GAS操作差值：{difference_value}")
        usdt = Calculate().change_usdt_amount(difference_value, self.main_currency_name)
        INFO.logger.warning(f"平台钱包主链币充值GAS操作差值（USDT）：{usdt}")
        # 断言减少的GAS 是否是充值GAS
        assert difference_value == Decimal(total), '断言减少的GAS 是否是充值GAS'

        INFO.logger.info('链上GAS充值测试通过！')

    @staticmethod
    def get_platform(_id, currency):
        """
        获取平台账户资产
        :param _id:
        :param currency:
        :return:
        """
        params_balances = dict()
        params_balances['currency'] = currency
        params_balances['id'] = _id
        # 查询余额
        INFO.logger.info('')
        INFO.logger.info('请求后台查询平台账户余额')
        result = HttpRequest.post(url=f'/manager/admin-address/balances', data=params_balances, client='admin',
                                  verify=False)
        balance = result['data'][currency]

        return balance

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

    def teardown_class(self):
        # 如果之前的测试用例没有通过，则不会执行下面的操作
        if not self.test_case_passed:
            return

        # 删除充值订单
        _sql = (f"delete from `superex_trade`.user_currency_order "
                f"where user_id = {self.user_id} and currency = '{self.currency}'")
        self.db.execute(_sql)

        # 删除充值GAS的订单
        # if self.is_token:
        #     _sql = (f"# delete from `superex_trade`.user_currency_order "
        #             f"where user_id = {self.user_id} and currency = '{self.main_currency_name}'")
        #     self.db.execute(_sql)


if __name__ == '__main__':
    pass
