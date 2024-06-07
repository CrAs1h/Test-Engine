import allure

from model.superex_free_trade import SuperexFreeTrade
from utils.requests_tools.request_control import HttpRequest


@allure.epic("自由区")
@allure.feature("自由区")
@allure.severity("blocker")
class TestCheckLimit:

    def test_check_limit(self):
        url = '/free-spot-order/v3/check-limit'
        result = HttpRequest.get(url=url, client='app')
        if result['code'] == 200:
            assert result['code'] == 200
        else:
            assert result['msg'] == '上币总资产不足'
            db = SuperexFreeTrade.global_config(type=2)
            assert result['data'] == db[0]['content']
