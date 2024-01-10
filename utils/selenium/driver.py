# _*_ coding: utf-8 _*_
# Time:     2024/1/8 17:04
# Author:   Otter.Lin
# Describe:
"""
# 基础使用教程
https://oollxianluo.blog.csdn.net/article/details/133297479?spm=1001.2101.3001.6650.3&utm_medium=distribute.pc_relevant.none-task-blog-2%7Edefault%7EYuanLiJiHua%7EPosition-3-133297479-blog-82222854.235%5Ev39%5Epc_relevant_default_base&depth_1-utm_source=distribute.pc_relevant.none-task-blog-2%7Edefault%7EYuanLiJiHua%7EPosition-3-133297479-blog-82222854.235%5Ev39%5Epc_relevant_default_base&utm_relevant_index=4
ps : 可以绕过安装浏览器驱动部分，因为现在的 PYTHON 包自己就带了驱动
"""
# https://googlechromelabs.github.io/chrome-for-testing/
# https://kling.cn/detail/65535bd709082.html
# https://developer.microsoft.com/en-us/microsoft-edge/tools/webdriver/?form=MA13LH#downloads
# https://blog.csdn.net/qq_51447436/article/details/133612604
import time

from selenium.common.exceptions import WebDriverException
from selenium import webdriver
from selenium.webdriver.chrome.service import Service

from webdriver_manager.chrome import ChromeDriverManager


class Driver:

    def __init__(self, _url):
        self.url = _url

    def get_driver(self):
        options = webdriver.ChromeOptions()
        # 解决selenium无法访问https的问题
        options.add_argument("--ignore-certificate-errors")
        # 允许忽略localhost上的TLS/SSL错误
        options.add_argument("--allow-insecure-localhost")
        # 无图形界面
        # options.add_argument("--headless")
        options.add_argument('--no-sandbox')  # 解决DevToolsActivePort文件不存在的报错
        options.add_argument("--user-agent=Mozilla/5.0 (Linux; Android 6.0; Nexus 5 Build/MRA58N) "
                             "AppleWebKit/537.36 (KHTML, like Gecko) Chrome/119.0.0.0 Mobile Safari/537.36")
        # 获取当前浏览器匹配的驱动
        service = Service(ChromeDriverManager().install())
        driver = webdriver.Chrome(options=options, service=service)
        # 设置窗口大小，设置为1920*1080
        driver.maximize_window()
        # driver.set_window_rect(0, 0, 1980, 1080)
        # 访问URL
        driver.get(self.url)

        return driver

    @staticmethod
    def wait_for_ready_state_complete(driver, timeout=30):
        """
        等待页面完全加载完成
        :param driver: 浏览器驱动
        :param timeout: 超时时间
        :return:
        """
        # 开始时间
        start_ms = time.time() * 1000
        # 设置的结束时间
        stop_ms = start_ms + (timeout * 1000)
        for x in range(int(timeout * 10)):
            try:
                # 获取页面的状态
                ready_state = driver.execute_script("return document.readyState")
            except WebDriverException:
                # 如果有driver的错误，执行js会失败，就直接跳过
                time.sleep(0.03)
                return True
            # 如果页面元素全部加载完成，返回True
            if ready_state == "complete":
                time.sleep(0.01)
                return True
            else:
                now_ms = time.time() * 1000
                # 如果超时了就break
                if now_ms >= stop_ms:
                    break
                time.sleep(0.1)
        raise Exception("打开网页时，页面元素在%s秒后仍然没有完全加载完" % timeout)


if __name__ == '__main__':
    url = 'https://polygonscan.com/tx/0xae3087740815e53e7a4ef78b929c462710530dc7a8254dab266d2c0836f4cec3'
    test = Driver(url).get_driver()
    print(test)
