import time

import pytest
import allure
import requests
import ast

from common.setting import ensure_path_sep
from utils.requests_tools.request_control import cache_regular
from utils.logging.log_control import INFO, ERROR, WARNING
from utils.other.models import TestCase, Config
from utils.read_files_tools.clean_files import del_file
from utils.allure.allure_tools import allure_step, allure_step_no
from utils.cache_process.cache_control import CacheHandler
from utils.read_files_tools.yaml_control import GetYamlData
from utils.other.token_utils import TokenUtils

_data = GetYamlData(ensure_path_sep("\\common\\config.yaml")).get_yaml_data()
config = Config(**_data)


@pytest.fixture(scope="session", autouse=False)
def clear_report():
    """如clean命名无法删除报告，这里手动删除"""
    del_file(ensure_path_sep("\\report"))


@pytest.fixture(scope="session", autouse=True)
def applet_login():
    """
    获取登录的token
    :return:
    """
    with open(ensure_path_sep("/cache/app_0001_token"), "r", encoding="utf-8") as f:
        t = f.read()
    CacheHandler.update_cache(cache_name='pc_token', value=t)
    return
    url = config.host + '/aliex-user/login-without-code'

    data = dict()
    data['username'] = 'test_engine_0001@gmail.com'
    data['password'] = 'Aa123456'
    data['client'] = 1
    data['language'] = config.language
    data['behaviorToken'] = '6d144f8b-425d-489e-921b-e38f8156e09d'

    headers = dict()
    headers['Content-Type'] = 'application/x-www-form-urlencoded'
    headers['language'] = config.language
    headers['userAgent'] = 'TEST ENGINE'
    # 请求登录接口 ，verify 关闭SSL认证
    res = requests.post(url=url, data=data, headers=headers, verify=False)

    token = res.json()
    CacheHandler.update_cache(cache_name='pc_token', value=token)
    INFO.logger.info("小程序登录成功@")


@pytest.fixture(scope="session", autouse=True)
def member_detail():
    """
    获取登录的token
    :return:
    """
    with open(ensure_path_sep("/cache/app_0001_token"), "r", encoding="utf-8") as f:
        to = f.read()
    t = TokenUtils().jwt_decode(to)
    CacheHandler.update_cache(cache_name='user_id', value=t['userId'])
    CacheHandler.update_cache(cache_name='user_name', value=t['userName'])

    return
    url = config.host + '/api/member/detail'
    data = {}
    headers = {
        'Content-Type': 'application/x-www-form-urlencoded',
        'Authorization': CacheHandler.get_cache('applet_token')
    }
    # 请求登录接口
    res = requests.get(url=url, data=data, headers=headers, verify=False).json()
    CacheHandler.update_cache(cache_name='member_id', value=res['data']['member_infos']['member_id'])
    CacheHandler.update_cache(cache_name='share_code', value=res['data']['member_infos']['share_code'])
    CacheHandler.update_cache(cache_name='username', value=res['data']['username'])
    INFO.logger.info("获取用户信息成功@")


def pytest_collection_modifyitems(items):
    """
    测试用例收集完成时，将收集到的 item 的 name 和 node_id 的中文显示在控制台上
    :return:
    """
    for item in items:
        item.name = item.name.encode("utf-8").decode("unicode_escape")
        item._nodeid = item.nodeid.encode("utf-8").decode("unicode_escape")

    # 期望用例顺序
    # print("收集到的测试用例:%s" % items)
    appoint_items = ["test_get_user_info", "test_collect_addtool", "test_Cart_List", "test_ADD", "test_Guest_ADD",
                     "test_Clear_Cart_Item"]

    # 指定运行顺序
    run_items = []
    for i in appoint_items:
        for item in items:
            module_item = item.name.split("[")[0]
            if i == module_item:
                run_items.append(item)

    for i in run_items:
        run_index = run_items.index(i)
        items_index = items.index(i)

        if run_index != items_index:
            n_data = items[run_index]
            run_index = items.index(n_data)
            items[items_index], items[run_index] = items[run_index], items[items_index]


def pytest_configure(config):
    config.addinivalue_line("markers", 'smoke')
    config.addinivalue_line("markers", '回归测试')


@pytest.fixture(scope="function", autouse=True)
def case_skip(in_data=None):
    """处理跳过用例"""
    if in_data:
        in_data = TestCase(**in_data)
        if ast.literal_eval(cache_regular(str(in_data.is_run))) is False:
            allure.dynamic.title(in_data.detail)
            allure_step_no(f"请求URL: {in_data.is_run}")
            allure_step_no(f"请求方式: {in_data.method}")
            allure_step("请求头: ", in_data.headers)
            allure_step("请求数据: ", in_data.data)
            allure_step("依赖数据: ", in_data.dependence_case_data)
            allure_step("预期数据: ", in_data.assert_data)
            pytest.skip()
    else:
        # 自定义类
        # todo 自定义类的写入报告数据
        pass


def pytest_terminal_summary(terminalreporter):
    """
    收集测试结果
    """

    _PASSED = len([i for i in terminalreporter.stats.get('passed', []) if i.when != 'teardown'])
    _ERROR = len([i for i in terminalreporter.stats.get('error', []) if i.when != 'teardown'])
    _FAILED = len([i for i in terminalreporter.stats.get('failed', []) if i.when != 'teardown'])
    _SKIPPED = len([i for i in terminalreporter.stats.get('skipped', []) if i.when != 'teardown'])
    _TOTAL = terminalreporter._numcollected
    _TIMES = time.time() - terminalreporter._sessionstarttime
    INFO.logger.error(f"用例总数: {_TOTAL}")
    INFO.logger.error(f"异常用例数: {_ERROR}")
    ERROR.logger.error(f"失败用例数: {_FAILED}")
    WARNING.logger.warning(f"跳过用例数: {_SKIPPED}")
    INFO.logger.info("用例执行时长: %.2f" % _TIMES + " s")

    try:
        _RATE = _PASSED / _TOTAL * 100
        INFO.logger.info("用例成功率: %.2f" % _RATE + " %")
    except ZeroDivisionError:
        INFO.logger.info("用例成功率: 0.00 %")


if __name__ == '__main__':
    member_detail()
    # applet_member_detail()
