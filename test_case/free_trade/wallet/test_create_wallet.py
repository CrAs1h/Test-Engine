from time import sleep

import allure

from model.superex_free_trade import SuperexFreeTrade
from utils.cache_process.cache_control import CacheHandler
from utils.logging.log_decorator import INFO
from utils.requests_tools.request_control import HttpRequest
from utils.selenium.driver import Driver
from . import *

"""
测试内容：
* 链上充值（包含归集以及代币充值GAS的测试流程）
* 测试成功后会删除该用户的所有充值、归集、GAS充值订单

注意事项：
* 【必读！！！】测试币的所有配置都使用【后台】的【默认配置】进行充提操作
* 测试前请检查所有 【TODO】 内容
* 本脚本只在测试环境运行
"""


@allure.epic("自由区")
@allure.feature("云钱包")
@allure.severity("normal")
class TestCloudWallet:

    def setup_class(self):
        # TODO 测试链 ERC20 BEP20 SOLANA
        self.protocol = 'ERC20'
        # TODO 测试币
        self.currency = 'rETHR'
        self.currency_id = None
        self.user_id = CacheHandler.get_cache('user_id')
        # 充币地址
        self.charge_address = None

    def test_create_new_wallet(self):
        # 获取当前支持的链地址
        support_chain_list = [x['name'] for x in SuperexFreeTrade.chain(status=1)]
        INFO.logger.info(f"当前支持的链：{support_chain_list}")
        if self.protocol not in support_chain_list:
            raise ValueError('当前链不支持充值功能')

        # 获取链下支持的币种
        support_currency_list = [x['currency'] for x in
                                 SuperexFreeTrade.currency(protocol=self.protocol, inflow_type=1)]
        INFO.logger.info(f"当前链支持的币种：{support_currency_list}")
        if self.currency not in support_currency_list:
            raise ValueError('当前币种暂不支持充值')
        else:
            for item in support_currency_list:
                if self.currency == item['currency']:
                    self.currency_id = item['id']
                    continue

        # 查询用户该类型的钱包是否创建过
        if self.protocol in ['ERC20', 'BEP20']:
            self.real_protocol = 'WEB3J'
        else:
            self.real_protocol = self.protocol
        user_address_list = SuperexFreeTrade.user_charge_address(user_id=self.user_id, protocol=self.real_protocol)
        if len(user_address_list) > 0:
            INFO.logger.info(f'钱包个数：{len(user_address_list)}个')
            INFO.logger.error(f'钱包地址已经创建，请先删除该钱包后进行后续操作，执行SQL： \n'
                              f'delete * from SuperexFreeTrade.user_charge_address '
                              f'where user_id={self.user_id} and protocol={self.real_protocol}')
            raise ValueError('请确认钱包当前用户没有创建过钱包')
        else:
            INFO.logger.info('当前用户没有创建过钱包可以执行测试')

        # TODO 获取钱包地址
        INFO.logger.info('请求获取钱包充值地址')
        address_result = HttpRequest.post(
            url=f'/wallet/user-wallet-address/recharge-address/{self.currency_id}',
            client='app',
            verify=False
        )
        address_db_result = SuperexFreeTrade.user_charge_address(
            user_id=self.user_id,
            protocol=self.real_protocol,
            _assert=True
        )
        self.charge_address = address_db_result[0]['地址']
        assert address_result['data']['地址'] == self.charge_address

        # 获取区块链访问地址
        if self.protocol == 'ERC20':
            browser_url = ERC20 + self.charge_address
        elif self.protocol == 'BEP20':
            browser_url = BEP20 + self.charge_address
        elif self.protocol == 'SOLANA':
            browser_url = SOLANA + self.charge_address
        else:
            raise ValueError('所选择的链，当前不支持自动化断言')

        # TODO 访问Token合法性 ,请人工校验
        INFO.logger.info('请人工核验钱包地址合法性')
        Driver(browser_url).get_driver()
        sleep(10)

        # 钱包已经创建，重新获取钱包地址
        INFO.logger.info('请求获取钱包充值地址')
        address_result = HttpRequest.post(
            url=f'/wallet/user-wallet-address/recharge-address/{self.currency_id}',
            client='app',
            verify=False
        )
        assert address_result['data']['地址'] == self.charge_address


if __name__ == '__main__':
    pass
