import allure

from utils.logging.log_decorator import INFO
from utils.requests_tools.request_control import HttpRequest


@allure.epic("自由区")
@allure.feature("自由区")
@allure.severity("blocker")
class TestCheckLimit:

    def test_check_limit(self):
        url = '/v3/check-limit'
        result = HttpRequest.get(url=url, client='app')
        if result['code'] == 200:
            assert result['code'] == 200
        else:
            assert result['msg'] == ' Your total asset needs Greater than 1000U'
            INFO.logger.error('余额不足')
