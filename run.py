import os

import traceback
import pytest

from utils.other.models import NotificationType
from utils.allure.allure_report_data import AllureFileClean
from utils.logging.log_control import INFO
from utils.notify.ding_talk import DingTalkSendMsg
from utils.allure.error_case_excel import ErrorCaseExcel
from utils import config
from utils.read_files_tools.case_automatic_control import TestCaseAutomaticGeneration


# TODO 加入 marks 功能
def run():
    t = input('是否需要重新生成所有测试用例？  qa:是   其他：否')
    if t == 'qa':
        TestCaseAutomaticGeneration().get_case_automatic()
    # 从配置文件中获取项目名称
    try:
        INFO.logger.info('START')

        # 判断现有的测试用例，如果未生成测试代码，则自动生成
        # TestCaseAutomaticGeneration().get_case_automatic()

        pytest.main(['-s', '-W', 'ignore:Module already imported:pytest.PytestWarning', '--alluredir', './report/tmp',
                     "--clean-alluredir"])
        #
        # pytest.main(['-s', '-W', 'ignore:Module already imported:pytest.PytestWarning'])

        """
        --reruns: 失败重跑次数
        --count: 重复执行次数
        -v: 显示错误位置以及错误的详细信息
        -s: 等价于 pytest --capture=no 可以捕获print函数的输出
        -q: 简化输出信息
        -m: 运行指定标签的测试用例
        -x: 一旦错误，则停止运行
        --maxfail: 设置最大失败次数，当超出这个阈值时，则不会在执行测试用例
        --reruns=3", "--reruns-delay=2
        """

        os.system(r"allure generate ./report/tmp -o ./report/html --clean")

        allure_data = AllureFileClean().get_case_count()
        notification_mapping = {
            NotificationType.DING_TALK.value: DingTalkSendMsg(allure_data).send_ding_notification,
            # NotificationType.EMAIL.value: SendEmail(allure_data).send_main,
        }

        if config.notification_type != NotificationType.DEFAULT.value:
            notification_mapping.get(config.notification_type)()

        if config.excel_report:
            ErrorCaseExcel().write_case()

        # 程序运行之后，自动启动报告，如果不想启动报告，可注释这段代码
        os.system(f"allure serve ./report/tmp -h 127.0.0.1 -p 9991")

    except Exception:
        # 如有异常，相关异常发送邮件
        e = traceback.format_exc()
        # send_email = SendEmail(AllureFileClean.get_case_count())
        # send_email.error_mail(e)
        raise e


if __name__ == '__main__':
    run()
