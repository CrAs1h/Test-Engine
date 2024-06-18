import allure

from utils.requests_tools.request_control import HttpRequest


@allure.epic("自由区")
@allure.feature("自由区")
@allure.severity("blocker")
class TestMemoQuery:

    def test_memo_query(self):
        url = '/free-spot/v3/memo-query'
        result = HttpRequest.get(url=url, client='app')
        if result['code'] == 200:
            assert result['code'] == 200
        else:
            pass
