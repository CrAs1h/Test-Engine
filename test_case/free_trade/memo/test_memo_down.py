import allure
import pytest

from utils.database.mysql_control import MysqlDB
from utils.requests_tools.request_control import HttpRequest


@allure.epic("自由区")
@allure.feature("副本下架")
@allure.severity("blocker")
class TestMemoDown:
    db = MysqlDB()
    url = 'http://192.168.66.166:30289/v3/private/memo/down'


    @classmethod
    def setup_class(cls):
        pass
    @pytest.mark.run(order=2)
    @allure.story("副本退市下架定时任务调度-每日一次")
    def test_memo_down(self):
        HttpRequest.get(self.url)
