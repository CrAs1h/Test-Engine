import allure

from random import choice

import pytest

from utils.logging.log_decorator import INFO
from utils.requests_tools.request_control import HttpRequest


@allure.epic("自由区")
@allure.feature("自由区")
@allure.severity("blocker")
class TestCheckCoin:
    # 返回数据
    return_data = None

    def test_choose_protocol(self):
        # protocol_list = ['BSC', 'ETH', 'SOL', 'BRC20', 'ARC20', 'TAP']
        protocol_list = ['ETH']
        protocol = choice(protocol_list)
        if protocol == 'ETH':
            address_list = ['0xbf5495Efe5DB9ce00f80364C8B423567e58d2110']
            address = choice(address_list)
            data = self.get_coin_info('ETH', address)
            return_data = protocol, address, data['currency'], data['currencyFull'], data['currencyDigit']
            TestCheckCoin.return_data = return_data
        elif protocol == 'BSC':
            pass
        elif protocol == 'SOL':
            pass
        elif protocol == 'BRC20':
            pass
        elif protocol == 'ARC20':
            pass
        elif protocol == 'TAP':
            pass
        else:
            pass
    def test_tt(self):
        print(21312213)
    def get_coin_info(self, protocol, name):
        url = ''
        params = {
            'protocol': protocol,
            'name': name
        }
        t = {
            "currency": "rETH",
            "currencyFull": "Rocket Pool ETH",
            "currencyDigit": 20,
        }
        return t
        # HttpRequest.post(url=url, params=)


