# _*_ coding: utf-8 _*_
# Time:     2024/1/22 17:20
# Author:   Otter.Lin
# Describe:
import allure
from utils.database.impala import Impala
from utils.logging.log_decorator import INFO
from utils.context_function.time import TimeUtils


# 数据埋点

class TestData:
    impala = Impala('ods')
    user_id = 20221021
    session_id = 273494406822883328

    @allure.story("打开APP")
    def test_open(self):
        sql = f"select * from ods_tracking_open where session_id='{self.session_id}' order by date_time desc limit 10"
        self.assert_data(sql)

    @allure.story("进入登录页面")
    def test_enter_log_in_page(self):
        sql = f"select * from ods_tracking_enter_log_in_page where  session_id='{self.session_id}' order by date_time desc limit 10"
        self.assert_data(sql)

    @allure.story("退出登陆页面")
    def test_leave_log_in_page(self):
        sql = f"select * from ods_tracking_leave_log_in_page where  session_id='{self.session_id}' order by date_time desc limit 10"
        self.assert_data(sql)

    @allure.story("进入注册页面")
    def test_enter_registion_page(self):
        sql = f"select * from ods_tracking_enter_registion_page where session_id='{self.session_id}' order by date_time desc limit 10"
        self.assert_data(sql)

    @allure.story("退出注册页面")
    def test_leave_registion_page(self):
        sql = f"select * from ods_tracking_leave_registion_page where  session_id='{self.session_id}'  order by date_time desc limit 10"
        self.assert_data(sql)

    @allure.story("发送登录请求")
    def test_log_in_request(self):
        sql = f"select * from ods_tracking_log_in_request where session_id='{self.session_id}' order by date_time desc limit 10"
        self.assert_data(sql)

    @allure.story("登录成功")
    def test_log_in_success(self):
        sql = f"select * from ods_tracking_log_in_success where  session_id='{self.session_id}'  order by date_time desc limit 10"
        self.assert_data(sql)

    @allure.story("登录失败")
    def test_log_in_failure(self):
        sql = f"select * from ods_tracking_log_in_failure where session_id='{self.session_id}'  order by date_time desc limit 10"
        self.assert_data(sql)

    @allure.story("发送注册请求")
    def test_submit_registion(self):
        sql = f"select * from ods_tracking_submit_registion where  session_id='{self.session_id}'  order by date_time desc limit 10"
        self.assert_data(sql)

    @allure.story("注册成功")
    def test_registion_success(self):
        sql = f"select * from ods_tracking_registion_success where  session_id='{self.session_id}'  order by date_time desc limit 10"
        self.assert_data(sql)

    @allure.story("注册失败")
    def test_registion_failure(self):
        sql = f"select * from ods_tracking_registion_failure where  session_id='{self.session_id}'  order by date_time desc limit 10"
        self.assert_data(sql)

    def assert_data(self, sql):
        INFO.logger.info(self.session_id)
        result = self.impala.query(sql)
        print()
        for item in result:
            print(TimeUtils().time_conversion(item['date_time']))
            print(item)

    def setup(self):
        INFO.logger.info('')
        INFO.logger.info('*' * 20 + 'start' + '*' * 20)

    def teardown(self):
        INFO.logger.info('*' * 20 + 'end' + '*' * 20)


if __name__ == '__main__':
    pass
