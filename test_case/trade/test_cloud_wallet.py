# _*_ coding: utf-8 _*_
# Time:     2024/1/2 9:46
# Author:   Otter.Lin
# Describe:
import allure
import pytest

from model.superex_trade import SuperexTrade
from utils.requests_tools.request_control import HttpRequest


@allure.epic("现货")
@allure.feature("云钱包")
@allure.severity("normal")
class TestCloudWallet:
    # 测试的币名
    currency = 'matic'
    # 测试的链名字
    protocol = 'POLYGON'
    currency_id = None
    # 充值地址
    charge_address = None

    @pytest.mark.run(order=1)
    @allure.story("钱包 - 基础数据获取")
    def test_init_data(self):
        """
        钱包地址的生成流程需要人工进行测试
        :return:
        """
        try:
            currency_id = SuperexTrade.currency_chain(currency=self.currency, protocol=self.protocol)[0]['id']
        except IndexError:
            raise IndexError('没有找到相对应的币或者链，请先配置 SuperexTrade.currency_chain')
        TestCloudWallet.currency_id = currency_id

        result = HttpRequest.post(url=f'/wallet/user-wallet-address/recharge-address/{self.currency_id}', client='app')
        assert result['code'] == 200
        TestCloudWallet.charge_address = result['data']['address']

    @pytest.mark.run(order=2)
    @allure.story("充值 - 站内充值")
    def test_assert_wallet_address(self):
        """
        todo 获取收款方钱包地址
        todo
        :return:
        """
        pass


if __name__ == '__main__':
    pass
