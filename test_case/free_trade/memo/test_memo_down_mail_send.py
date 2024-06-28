import allure
import pytest

from utils.database.mysql_control import MysqlDB
from utils.requests_tools.request_control import HttpRequest


@allure.epic("自由区")
@allure.feature("副本下架")
@allure.severity("blocker")
class TestMemoDownMainSend:
    db = MysqlDB()
    url = 'http://192.168.66.166:30289/v3/private/memo/sendMsg'

    @classmethod
    def setup_class(cls):
        pass

    @pytest.mark.run(order=2)
    @allure.story("副本延期邮件站内信推送定时任务调度-每日一次")
    def test_memo_email_send(self):
        HttpRequest.get(self.url)
