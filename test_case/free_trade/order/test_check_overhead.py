from random import choice

import allure

from model.superex_trade import SuperexTrade
from utils.requests_tools.request_control import HttpRequest


@allure.epic("自由区")
@allure.feature("自由区")
@allure.severity("blocker")
class TestCheckOverHead:

    def setup(self):
        self.url = '/free-spot-order/v3/check/overhead'

    @allure.story('正常请求')
    def test_check_over_head(self):
        param = {
            "protocol": "ERC20",
            "currencyAddress": "0xbf5495Efe5DB9ce00f80364C8B423567e58d2110"
        }
        result = HttpRequest.post(url=self.url, params=param, client='app')
        assert result['code'] == 200

    @allure.story('币在主板区已经存在 - erc20')
    def test_check_over_head_ecr_exits(self):
        erc20_spot_result = SuperexTrade.currency_chain(protocol='ERC20', smart_contract_address='is not null')
        erc = choice(erc20_spot_result)
        param = {
            "protocol": "ERC20",
            "currencyAddress": erc['smart_contract_address']
        }
        result = HttpRequest.post(url=self.url, params=param, client='app')
        assert result['msg'] == 'The currency already exists in the main board trading area'

    @allure.story('币在主板区已经存在 - other')
    def test_check_over_head_other_exits(self):
        other_spot_result = SuperexTrade.currency_chain(protocol="in ('BRC20','ARC20')",
                                                        smart_contract_address='is not null')
        other = choice(other_spot_result)
        param = {
            "protocol": other['protocol'],
            "currencyAddress": other['smart_contract_address']
        }
        result = HttpRequest.post(url=self.url, params=param, client='app')
        assert result['msg'] == 'The currency already exists in the main board trading area'

    @allure.story('币在主板区已经存在小写，添加的时候存大写')
    def test_check_over_head_upper(self):
        other_spot_result = SuperexTrade.currency_chain(protocol="in ('BRC20','ARC20')",
                                                        smart_contract_address='is not null')
        other = choice(other_spot_result)
        param = {
            "protocol": other['protocol'],
            "currencyAddress": str(other['smart_contract_address']).upper()
        }
        result = HttpRequest.post(url=self.url, params=param, client='app')
        assert result['code'] == 200

    @allure.story('币在主板区已经存在 - erc20 - 使用大写存地址')
    def test_check_over_head_ecr_exits(self):
        erc20_spot_result = SuperexTrade.currency_chain(protocol='ERC20', smart_contract_address='is not null')
        erc = choice(erc20_spot_result)
        param = {
            "protocol": "ERC20",
            "currencyAddress": str(erc['smart_contract_address']).upper()
        }
        result = HttpRequest.post(url=self.url, params=param, client='app')
        assert result['msg'] == 'The currency already exists in the main board trading area'
