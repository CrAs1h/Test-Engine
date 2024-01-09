# _*_ coding: utf-8 _*_
# Time:     2024/1/2 9:46
# Author:   Otter.Lin
# Describe:
from time import sleep, time
from random import uniform
from decimal import Decimal

import allure
import pytest

from common.setting import ensure_path_sep
from model.superex_trade import SuperexTrade

from utils.database.mysql_control import MysqlDB
from utils.database.redis import RedisHandler

from utils.requests_tools.request_control import HttpRequest
from utils.logging.log_decorator import INFO
from utils.read_files_tools.yaml_control import GetYamlData
from utils.cache_process.cache_control import CacheHandler
from utils.context_function.calculate import Calculate
from utils.context_function.time import TimeUtils

from utils.selenium.blockchina_browser import BlockchainBrowser


@allure.epic("现货")
@allure.feature("云钱包")
@allure.severity("normal")
class TestCloudWallet:
    # TODO 请先调小最低充值金额再进行转账 0.00000001
    # TODO 交易哈希
    hash = '0xf6c10e7346ae5533a490632a5c6b90bc119c6a79f052a717a07e2b415a944fa1'
    # TODO 测试的币名
    currency = 'matic'
    # TODO 测试的链名字
    protocol = 'POLYGON'
    # TODO 是否需要测试归集的情况
    collection = False
    # TODO 归集的最小数量 等价USDT
    collection_min_usdt = None
    # 满足归集的最低起充金额
    min_charge_amount = None
    # todo 浏览器刷新频率
    refresh_time = 20

    # 增加的资产
    add_amount = 10000
    # 会自动获取请求的用户ID
    user_id = 20220957
    # 充值地址
    charge_address = None
    # 原始链（无需配置自动赋值记录）
    init_protocol = None
    # 接受账户USERID
    receive_user_id = 20220958
    # 收款方钱包地址
    receive_address = None
    # 接收方已有资产
    receive_available = 0
    # 转账金额
    transfer_amount = 10
    # 区块浏览器交易链接  https://polygonscan.com/tx/${txId}
    base_url = ''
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
        if self.collection:
            # 这个币的折U价格
            price = Calculate().change_usdt_amount(1, self.currency)
            # 最低归集价值 / 现价 = 最低充值金额
            TestCloudWallet.min_charge_amount = self.collection_min_usdt / price
            INFO.logger.error(f'该币需要归集请确定，充值金额满足最低归集金额【{TestCloudWallet.min_charge_amount}】')

        # 这个长度是数据库的长度
        min_charge = 0.00000001
        _sql = (f"update superex_trade.currency_chain set inflow_min={str(min_charge)} "
                f"where id = {self.currency_id} and currency = '{self.currency}'")
        self.db.execute(_sql)

        # 获取所有链的配置
        currency_list = GetYamlData(ensure_path_sep("\\common\\currency.yaml")).get_yaml_data()
        for c in currency_list:
            if str(c).lower() == self.protocol.lower():
                TestCloudWallet.protocol = 'WEB3J'
                break
        INFO.logger.info(f"实际使用的链：【{self.protocol}】")

        # 获取钱包地址
        HttpRequest.post(url=f'/wallet/user-wallet-address/recharge-address/{self.currency_id}', client='app')
        sleep(1)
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
            # https://polygonscan.com/tx/${txId}
            TestCloudWallet.base_url = chain_config[0]['transaction_url']
        else:
            raise ValueError(f'[{self.init_protocol}],找不到或找到多条链的信息，请核实')

    def test_online_charge(self):
        """
        主链币和代币的区别，如果是代币充值那么归集的时候需要充值GAS ， 一般GAS 都会被消耗完
        TODO 修改最小冲币数量，让冲币走到加资产的流程
        :return:
        """
        INFO.logger.error(f"【充值地址】{self.charge_address}")
        INFO.logger.error(f"【最小充币数量】{self.charge_min_amount}")
        INFO.logger.error(f"【交易ID】{self.hash}")
        url = self.base_url.replace('${txId}', self.hash)
        f = getattr(BlockchainBrowser(url), str(self.init_protocol).lower())()

        while True:
            # 循环内做确认中的状态断言
            transactions = next(f)
            value = transactions.value
            gas = transactions.gas
            from_address = transactions.from_address
            to_address = transactions.to_address

            if transactions.status:
                break

            SuperexTrade.user_currency_order(user_id=self.user_id, currency_chain_id=self.currency_id,
                                             protocol=self.init_protocol, currency=self.currency,
                                             from_address=from_address, to_address=to_address, tx_id=self.hash,
                                             amount=value, gas=gas, total=value, type=1, status=1, _assert=True)
            sleep(self.refresh_time)

        # 等待系统同步
        INFO.logger.info('链上订单状态发生变更')
        sleep(10)

        # 循环外做确认到账的断言
        result = SuperexTrade.user_currency_order(user_id=self.user_id, currency_chain_id=self.currency_id,
                                                  protocol=self.init_protocol, currency=self.currency,
                                                  from_address=from_address, to_address=to_address, tx_id=self.hash,
                                                  amount=value, gas=gas, total=value, type=1, status=2, _assert=True)
        update_time = result[0]['update_time']
        end_time = TimeUtils.calculate_time(update_time, time_format='s', seconds=10)
        SuperexTrade.spot_finance_record(user_id=self.user_id, currency=self.currency, operation=7, amount=value,
                                         status=1, create_time=f"between '{update_time}' and '{end_time}'")
        # 归集最低金额提示验证
        if self.collection:
            if value > self.min_charge_amount:
                INFO.logger.error(f"充值数量【{value}】可能不满足归集的最低充值数量【{self.charge_min_amount}】")

        INFO.logger.error(f"【链上交易信息】{transactions.__dict__}")
        # 打印交易历史

    def teardown_class(self):
        """
        还原配置
        """
        # 重置最小充值数量
        _sql = (f"update superex_trade.currency_chain set inflow_min={str(self.charge_min_amount)} "
                f"where id = {self.currency_id} and currency = '{self.currency}'")
        self.db.execute(_sql)


if __name__ == '__main__':
    pass
