import allure

from random import choice, randint
from utils.logging.log_decorator import INFO
from utils.requests_tools.request_control import HttpRequest
from .test_check_coin import TestCheckCoin


@allure.epic("自由区")
@allure.feature("自由区")
@allure.severity("blocker")
class TestCreateMemo:

    @classmethod
    def setup_class(cls):
        # 获取币种信息
        TestCheckCoin().test_choose_protocol()
        protocol, address, currency, currency_full, currency_digit = TestCheckCoin().return_data
        url = '/v3/create-memo'
        create_memo_id = None
        base_param = {
            "protocol": protocol,
            "currencyAddress": address,
            "currency": currency,
            "currencyFull": currency_full,
            "priceTick": 15,
            "currencyDigit": currency_digit,
            "blockchainQuery": "https://etherscan.io/tokens",
            "content": "https://etherscan.io/tokens",
            "memo": currency + f'_FB{randint(1, 9999)}',
            "totalIssueAmount": "99999999",
            # "totalCirculation": "",
            "imgs": "https://etherscan.io/token/images/mantle_32.png",
            "issueTime": "2022-01-01 12:12:12",
            "whitePaper": "https://www.baidu.com",
            "officialWebsite": "https://www.google.com",
            # zh-CN,en,ja,ko,zhTC,ru,fa,uk,es,vi,fr
            "currencyInfoContentRequest": [
                {"language": "en", "content": "en"},
                {"language": "zhTC", "content": "zhTC"},
                {"language": "ja", "content": "ja"},
                {"language": "ko", "content": "ko"},
                {"language": "ru", "content": "ru"},
                {"language": "fa", "content": "fa"},
                {"language": "uk", "content": "uk"},
                {"language": "es", "content": "es"},
                {"language": "vi", "content": "vi"},
                {"language": "fr", "content": "fr"},
            ]
        }
        HttpRequest.post(url=url, params=base_param, client='app')

    @allure.story("正常创建交易对")
    def test_create_memo1(self):
        pass
