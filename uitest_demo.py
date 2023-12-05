#!/usr/bin/env python
# -*- coding: utf-8 -*-
# @Author: linlvfei2008@126.com
# @Date: 2023/12/5  22:54
# @Describe:
"""
# 基础使用教程
https://oollxianluo.blog.csdn.net/article/details/133297479?spm=1001.2101.3001.6650.3&utm_medium=distribute.pc_relevant.none-task-blog-2%7Edefault%7EYuanLiJiHua%7EPosition-3-133297479-blog-82222854.235%5Ev39%5Epc_relevant_default_base&depth_1-utm_source=distribute.pc_relevant.none-task-blog-2%7Edefault%7EYuanLiJiHua%7EPosition-3-133297479-blog-82222854.235%5Ev39%5Epc_relevant_default_base&utm_relevant_index=4
ps : 可以绕过安装浏览器驱动部分，因为现在的PYTHON 包自己就带了驱动
"""
import time

from selenium.common.exceptions import WebDriverException
from selenium import webdriver
from selenium.webdriver.common.by import By


class Demo:

    def __init__(self):
        self.url = 'https://www.superex.com/'

    def run(self):
        driver = self.get_driver()
        try:
            driver.get(self.url)
            # 等待页面元素都加载完成
            self.wait_for_ready_state_complete(driver)

            """
            从这里开始编写你的自动化脚本
            """
            # 关闭广告弹窗
            driver.find_element(By.XPATH, '//*[@id="app"]/div[2]/div/p/i').click()
            # 点击去登录
            driver.find_element(By.XPATH, '//*[@id="app"]/div[1]/div[1]/div[1]/div[2]/div[1]/a').click()
            # 等待跳页
            time.sleep(3)
            # 输入账号密码
            el_user = driver.find_element(By.XPATH,
                                          '//*[@id="app"]/div[1]/div[2]/div[2]/div[1]/form/div[1]/div/div/input')
            el_user.send_keys('test@gmail.com')
            el_pwd = driver.find_element(By.XPATH,
                                         '//*[@id="app"]/div[1]/div[2]/div[2]/div[1]/form/div[2]/div/div/input')
            el_pwd.send_keys('123456')
            # 点击登录
            driver.find_element(By.XPATH, '//*[@id="app"]/div[1]/div[2]/div[2]/div[1]/form/div[3]/div/button').click()

            # 等待人工输入验证码
            time.sleep(10)

            # todo 继续编写脚本。。。。

        except Exception as e:
            print("跳转地址出现异常，异常原因:%s" % e)
            return False
        return True

    @staticmethod
    def get_driver():
        options = webdriver.EdgeOptions()
        # 解决selenium无法访问https的问题
        options.add_argument("--ignore-certificate-errors")
        # 允许忽略localhost上的TLS/SSL错误
        options.add_argument("--allow-insecure-localhost")
        # 设置为无痕模式
        options.add_argument("--incognito")
        # 设置为无头模式
        # options.add_argument("--headless")
        # 解决卡顿
        options.add_argument("--disable-gpu")
        options.add_argument("--no-sandbox")
        options.add_argument("--disable-dev-shm-usage")
        driver = webdriver.Edge()
        # 设置窗口大小，设置为1920*1080
        driver.set_window_rect(0, 0, 1980, 1080)
        # 当前ChromeDriver驱动版本过低，无法正常使用。需要降低chrome版本
        # driver = webdriver.Chrome(ChromeDriverManager(url="https://registry.npmmirror.com/-/binary/chromedriver",
        #                                               latest_release_url="https://registry.npmmirror.com/-/binary/chromedriver/LATEST_RELEASE",
        #                                               version="114.0.5735.90",
        #                                               cache_valid_range=365).install(),
        #                           options=options)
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
    test = Demo()
    test.run()
