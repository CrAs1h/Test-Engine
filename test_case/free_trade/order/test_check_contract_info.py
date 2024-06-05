import allure

from utils.logging.log_decorator import INFO
from utils.requests_tools.request_control import HttpRequest


@allure.epic("自由区")
@allure.feature("自由区")
@allure.severity("blocker")
class TestCheckContractInfo:

    def test_check_contract_info(self):
        url = '/wallet/v3/private/wallet-rpc/contract-info'
        param = {
            'protocol':1,
            'contractAddress':1
        }
        result = HttpRequest.get(url=url, client='app')
        if result['code'] == 200:
            assert result['code'] == 200
        else:
            assert result['msg'] == ' Your total asset needs Greater than 1000U'
            INFO.logger.error('余额不足')
