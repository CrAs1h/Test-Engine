from random import choice, randint

import allure

from model.superex_free_trade import SuperexFreeTrade
from utils.requests_tools.request_control import HttpRequest


@allure.epic("自由区")
@allure.feature("自由区")
@allure.severity("blocker")
class TestCreateMemoExist:

    @classmethod
    def setup_class(cls):
        cls.url = '/free-spot-order/v3/create-memo/exist'

    @allure.story("正常创建副本")
    def test_create_memo(self):
        # 获取币种信息
        data = choice(SuperexFreeTrade.currency(protocol='is not null', user_id='20221021'))
        param = {
            "currencyId": data['id'],
            "memo": data['currency'] + str(randint(0, 99)),
            "currency": data['currency'],
            "protocol": data['protocol'],
            "currencyAddress": data['currency_address']
        }
        result = HttpRequest.post(url=self.url, params=param, client='app')
        assert result['code'] == 200

    @allure.story("相同的副本名称")
    def test_create_memo_exist(self):
        # 获取币种信息
        data = choice(SuperexFreeTrade.currency(protocol='is not null', user_id='20221021'))
        param = {
            "currencyId": data['id'],
            "memo": data['currency'],
            "currency": data['currency'],
            "protocol": data['protocol'],
            "currencyAddress": data['currency_address']
        }
        result = HttpRequest.post(url=self.url, params=param, client='app')

        assert result['code'] == 500
        assert result['msg'] == 'Duplicate title already exists, please re-enter'
