# _*_ coding: utf-8 _*_
# Time:     2024/1/2 9:46
# Author:   Otter.Lin
# Describe:
from time import sleep, time
from random import uniform
from decimal import Decimal

import allure
import pytest

from selenium.common.exceptions import WebDriverException
from selenium import webdriver
from selenium.webdriver.edge.service import Service
from selenium.webdriver.common.by import By

from common.setting import ensure_path_sep
from model.superex_trade import SuperexTrade

from utils.database.mysql_control import MysqlDB
from utils.database.redis import RedisHandler

from utils.requests_tools.request_control import HttpRequest
from utils.logging.log_decorator import INFO
from utils.read_files_tools.yaml_control import GetYamlData
from utils.cache_process.cache_control import CacheHandler


# https://googlechromelabs.github.io/chrome-for-testing/
# https://kling.cn/detail/65535bd709082.html
# https://developer.microsoft.com/en-us/microsoft-edge/tools/webdriver/?form=MA13LH#downloads
# https://blog.csdn.net/qq_51447436/article/details/133612604
@allure.epic("现货")
@allure.feature("云钱包")
@allure.severity("normal")
class TestCloudWallet:
    # 测试的币名
    currency = 'matic'
    # 测试的链名字
    protocol = 'POLYGON'
    init_protocol = None
    # 增加的资产
    add_amount = 10000
    # 会自动获取请求的用户ID
    user_id = None
    # 充值地址
    charge_address = None

    # 接受账户USERID
    receive_user_id = 20220958
    # 收款方钱包地址
    receive_address = None
    # 接收方已有资产
    receive_available = 0
    # 转账金额
    transfer_amount = 10

    """
    币的基础信息
    """
    currency_id = None
    charge_min_amount = None
    withdraw_min_amount = None
    withdraw_max_amount = None
    auto_audit_amount = None

    db = MysqlDB()
    r = RedisHandler()

    def setup_class(self):
        """
        保存一些基础信息
        :return:
        """
        INFO.logger.info(f"当前测试的币种：【{self.currency}】，使用的链：【{self.protocol}】")
        try:
            currency = SuperexTrade.currency_chain(currency=self.currency, protocol=self.protocol)[0]
        except IndexError:
            raise IndexError('没有找到相对应的币或者链，请先配置 SuperexTrade.currency_chain')
        # 保存一些基础信息
        TestCloudWallet.init_protocol = self.protocol
        TestCloudWallet.currency_id = currency['id']
        TestCloudWallet.charge_min_amount = currency['inflow_min']
        TestCloudWallet.withdraw_min_amount = currency['outflow_min']
        TestCloudWallet.withdraw_max_amount = currency['outflow_max']
        TestCloudWallet.auto_audit_amount = currency['outflow_automatic']

        if currency['inflow_type'] == 0:
            INFO.logger.error('请注意当前币种无法进行充值')

        if currency['outflow_type'] == 0:
            INFO.logger.error('请注意当前币种无法进行提币')

        if currency['status'] == 0:
            INFO.logger.error('请注意当前币种已经禁用')

        # 获取所有链的配置
        currency_list = GetYamlData(ensure_path_sep("\\common\\currency.yaml")).get_yaml_data()
        for c in currency_list:
            if str(c).lower() == self.protocol.lower():
                TestCloudWallet.protocol = 'WEB3J'
                break
        INFO.logger.info(f"实际使用的链：【{self.protocol}】")

        # 获取用户资产
        result = SuperexTrade.spot_user_assets(user_id=self.receive_user_id, currency=self.currency)
        TestCloudWallet.receive_available = result[0]['available']

    @pytest.mark.run(order=2)
    @allure.story("钱包 - 基础数据获取")
    def test_get_new_wallet(self):
        """
        删除已经存在的钱包地址
        调用接口获取钱包地址
        测试脚本从数据库获取地址做比较
        :return:
        """
        INFO.logger.warning(f"开始测试从零创建钱包的CASE，开始删除已经存在的钱包地址")
        if self.user_id is None:
            TestCloudWallet.user_id = CacheHandler.get_cache('user_id')

        # 根据类型删除钱包地址
        if self.protocol == 'WEB3J':
            self.db.execute(
                f"delete from `superex_trade`.user_charge_address "
                f"where protocol='WEB3J' and user_id={self.user_id}"
            )
        else:
            self.db.execute(
                f"delete from `superex_trade`.user_charge_address "
                f"where currency='{self.currency}' and protocol='{self.protocol}' and user_id={self.user_id}"
            )
        # 请求获取地址
        result = HttpRequest.post(url=f'/wallet/user-wallet-address/recharge-address/{self.currency_id}', client='app')
        # 等待请求生成数据
        sleep(1)
        # 获取数据库钱包地址
        data_result = SuperexTrade.user_charge_address(
            currency=f'{self.currency}',
            protocol=f'{self.protocol}',
            user_id=f'{self.user_id}'
        )
        # 开始断言
        if len(data_result) == 1:
            assert result['data']['address'] == data_result[0]['address']
            TestCloudWallet.charge_address = result['data']['address']
            INFO.logger.info('钱包地址断言成功！')
        else:
            raise AssertionError('在查询钱包地址时，没有发现地址或者出现多个钱包地址')

        # 第二次测试，测试场景：已有钱包地址直接获取
        # 请求获取地址
        result = HttpRequest.post(url=f'/wallet/user-wallet-address/recharge-address/{self.currency_id}', client='app')
        assert result['data']['address'] == TestCloudWallet.charge_address

    @pytest.mark.run(order=2)
    @allure.story("充值/提现 - 站内 - 小额自动审核")
    def test_assert_wallet_address(self):
        """
        根据数据库已有的钱包地址（除自己外），给任意两个人分别转账，然后断言
        STEP 先给自己增加资产
        STEP 获取收款方钱包地址
        STEP 生成在最小提币数量，和自动审核数量之间的随机提币金额
        TODO 自动审核门槛，没有暂不处理的订单，总提币金额要大于入金金额，总的提币次数要小于平台设置的总次数
        TODO 计算手续费
        STEP 断言资产和转账记录表
        :return:
        """
        # 给发送方(自己)增加资产
        _sql = (f"update superex_trade.spot_user_assets set available={self.add_amount} "
                f"where currency='{self.currency}' and user_id={self.user_id}")
        self.db.execute(_sql)
        INFO.logger.info(f'已增加发送方资产：{self.add_amount}')

        # 增加自己的总入金金额
        _sql = (f"INSERT INTO `superex_trade`.`user_currency_order` (`user_id`, `currency_chain_id`, `protocol`,"
                f" `currency`, `from_address`, `to_address`, `tx_id`, `amount`, `new_price`, `fee`, `gas`,"
                f" `total`, `type`, `status`, `nonce`, `is_exception`, `inflow_min`, `confirmation_amount`, "
                f"`block_time`, `reject_reason`, `exception_reason`, `create_time`, `updater`, `update_time`, "
                f"`token_id`, `is_collect`, `latest_notes`) VALUES ({self.user_id}, {self.currency_id}, "
                f"'{self.init_protocol}', '{self.currency}',"
                f" '0xa7be45ae5e7052d2a895b25f59109503deab9b4b', '{self.charge_address}',"
                f" '', {self.add_amount}, 1, 0, 0,"
                f" {self.add_amount}, 1, 2, NULL, 0, NULL, 20, NULL, NULL, NULL, '2024-01-05 13:52:40', "
                f"1, '2024-01-05 13:52:39', NULL, 0, NULL)")
        self.db.execute(_sql)

        # 获取数据库已有的钱包地址
        if self.protocol == 'WEB3J':
            wallet_list = SuperexTrade.user_charge_address(protocol='WEB3J', user_id=self.receive_user_id)
        else:
            wallet_list = SuperexTrade.user_charge_address(currency=self.currency,
                                                           protocol=self.protocol, user_id=self.receive_user_id)
        if len(wallet_list) != 1:
            raise ValueError(f"接收者用户ID：{self.receive_user_id},找不到对应的钱包地址")
        else:
            TestCloudWallet.receive_address = wallet_list[0]['address']
            INFO.logger.info(f'接收者ID:{self.receive_user_id}, 钱包地址：{self.receive_address}')

        # 往 REDIS 写入验证码
        self.r.set_string('user:validateCode:1-34554435354', 111111)
        self.r.set_string('user:validateCode:test_engine_0001@gmail.com', 111111)

        # 生成在最小提币数量，和自动审核数量之间的随机提币金额
        TestCloudWallet.transfer_amount = round(
            uniform(float(self.withdraw_min_amount), float(self.auto_audit_amount)), 2
        )
        # 组装请求
        data = dict()
        data['address'] = self.receive_address
        data['num'] = self.transfer_amount
        data['mailCode'] = '111111'
        data['phoneCode'] = '111111'
        result = HttpRequest.post(url=f'/wallet/wallet/withdraw/{self.currency_id}', params=data, client='app')
        assert result['data']
        INFO.logger.info(f"转账金额：{self.transfer_amount}，转账审核门槛：{self.auto_audit_amount}")
        INFO.logger.info('申请转账成功！')

        # TODO 计算扣款的手续费

        # 断言资产信息
        """
        发送方
        """
        send_available = Decimal(str(self.add_amount)) - Decimal(str(self.transfer_amount))
        SuperexTrade.spot_user_assets(user_id=self.user_id, currency=self.currency, available=str(send_available),
                                      _assert=True)
        SuperexTrade.user_currency_order(user_id=self.user_id, currency_chain_id=self.currency_id,
                                         protocol=self.init_protocol, currency=self.currency,
                                         from_address=self.charge_address, to_address=self.receive_address,
                                         amount=self.transfer_amount, total=self.transfer_amount, type=11, status=2,
                                         _assert=True)
        """
        接收方
        """
        receive_available = Decimal(str(self.receive_available)) + Decimal(str(self.transfer_amount))
        SuperexTrade.spot_user_assets(user_id=self.receive_available, currency=self.currency,
                                      available=str(receive_available), _assert=True)
        SuperexTrade.user_currency_order(user_id=self.receive_user_id, currency_chain_id=self.currency_id,
                                         protocol=self.init_protocol, currency=self.currency,
                                         from_address=self.charge_address, to_address=self.receive_address,
                                         amount=self.transfer_amount, total=self.transfer_amount, type=12, status=2,
                                         _assert=True)

    def test_online_charge(self):
        """
        链上充值
        STEP 用 自动化脚本打开浏览器的小狐狸

        :return:
        """
        self.open_url()
        pass

    def chrome(self):
        options = webdriver.ChromeOptions()
        # 解决selenium无法访问https的问题
        options.add_argument("--ignore-certificate-errors")
        # 允许忽略localhost上的TLS/SSL错误
        options.add_argument("--allow-insecure-localhost")
        # 设置成用户自己的数据目录
        # options.add_argument("--user-data-dir=" + r"C:/Users/Administrator/AppData/Local/Google/Chrome/User Data")
        options.add_argument("--user-data-dir=" + r"C:/Users/win10/AppData/Local/Google/Chrome/User Data")
        from webdriver_manager.chrome import ChromeDriverManager
        # 创建一个Service对象
        service = Service(ChromeDriverManager().install())
        driver = webdriver.Chrome(options=options, service=service)
        # driver = webdriver.Chrome(options=options, executable_path='chromedriver.exeの場所')
        # 设置窗口大小，设置为1920*1080
        driver.set_window_rect(0, 0, 1090, 720)
        return driver

    def edge(self):
        options = webdriver.EdgeOptions()
        # 解决selenium无法访问https的问题
        options.add_argument("--ignore-certificate-errors")
        # 允许忽略localhost上的TLS/SSL错误
        options.add_argument("--allow-insecure-localhost")
        # 设置成用户自己的数据目录
        options.add_argument("--user-data-dir=" + r"C:/Users/win10/AppData/Local/Microsoft/Edge/User Data")
        # options.add_argument('--headless')  # 浏览器不提供可视化页面. linux下如果系统不支持可视化不加这条会启动失败
        # options.add_argument('--no-sandbox')  # 解决DevToolsActivePort文件不存在的报错
        from webdriver_manager.microsoft import EdgeChromiumDriverManager
        # 创建一个Service对象
        service = Service(EdgeChromiumDriverManager().install())
        driver = webdriver.Edge(options=options, service=service)
        # 设置窗口大小，设置为1920*1080
        driver.set_window_rect(0, 0, 1090, 720)
        return driver

    def open_url(self):
        driver = self.chrome()

        try:
            # driver.get('https://www.163.com')

            driver.get('chrome-extension://nkbihfbeogaeaoehlefnkodbefgpgknn/home.html#unlock')
            # driver.get('extension://ejbalbakoplchlghecdalmeeeajnimhm/home.html#')
            # 等待页面元素都加载完成
            self.wait_for_ready_state_complete(driver)
            # 等待跳页
            sleep(3)
            print(driver.find_element(By.XPATH,'//*[@id="app-content"]/div/div[2]/div/div/div[2]'))
            # 输入账号密码
            # pwd = driver.find_element(By.XPATH, '//*[@id="password"]')
            # pwd.send_keys('feifei4953')

            # driver.find_element(By.XPATH, '//*[@id="app-content"]/div/div[2]/div/div/button').click()


        except Exception as e:
            print("跳转地址出现异常，异常原因:%s" % e)
            return False
        return True

    @staticmethod
    def wait_for_ready_state_complete(driver, timeout=30):
        """
        等待页面完全加载完成
        :param driver: 浏览器驱动
        :param timeout: 超时时间
        :return:
        """
        # 开始时间
        start_ms = time() * 1000
        # 设置的结束时间
        stop_ms = start_ms + (timeout * 1000)
        for x in range(int(timeout * 10)):
            try:
                # 获取页面的状态
                ready_state = driver.execute_script("return document.readyState")
            except WebDriverException:
                # 如果有driver的错误，执行js会失败，就直接跳过
                sleep(0.03)
                return True
            # 如果页面元素全部加载完成，返回True
            if ready_state == "complete":
                sleep(0.01)
                return True
            else:
                now_ms = time() * 1000
                # 如果超时了就break
                if now_ms >= stop_ms:
                    break
                sleep(0.1)
        raise Exception("打开网页时，页面元素在%s秒后仍然没有完全加载完" % timeout)

    def teardown_class(self):
        """
        清除测试数据
        :return:
        """
        # 现货资产
        _sql = f"delete from superex_trade.spot_user_assets where currency='{self.currency}' and user_id={self.user_id}"
        # self.db.execute(_sql)
        INFO.logger.warning('现货记录已删除')

        _sql = f"delete from `superex_trade`.user_currency_order where user_id={self.user_id} and currency='{self.currency}'"
        # self.db.execute(_sql)
        INFO.logger.warning('充提订单已经删除')


if __name__ == '__main__':
    pass
