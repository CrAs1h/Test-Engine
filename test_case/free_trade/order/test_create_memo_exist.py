import allure

from utils.requests_tools.request_control import HttpRequest


@allure.epic("自由区")
@allure.feature("自由区")
@allure.severity("blocker")
class TestCreateMemoExist:

    @classmethod
    def setup_class(cls):
        cls.url = '/v3/create-memo/exist'

    @allure.story("正常创建交易对")
    def test_create_memo(self):
        # 获取币种信息

        param = {
            "currencyId": 0,
            "memo": "",
            "currency": "",
            "protocol": "",
            "currencyAddress": ""
        }
        HttpRequest.post(url=self.url, params=param, client='app')
