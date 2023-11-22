# _*_ coding: utf-8 _*_
# Time:     2023/11/22 17:02
# Author:   Otter.Lin
# Describe:
import allure
import pytest

from utils.logging.log_decorator import INFO
from common.setting import root_path
from requests import get
from utils.read_files_tools.excel_control import OperatorExcel

e = OperatorExcel(root_path() + '/test_case/ai/多多AI小助手 - 问答库.xlsx')
page_data = e.read_all_excel('页面跳转')

# 页面跳转 - 现货
cn_page_case = list()
en_page_case = list()
for row in page_data:
    if row[0] == '中文':
        continue
    if row[1] is None:
        break
    cn_page_case.append((row[1], row[4]))
    en_page_case.append((row[3], row[4]))

# 页面跳转 - 理财
cn_finance_case = list()
en_finance_case = list()
# 页面跳转 - WEB3钱包
cn_wallet_case = list()
en_wallet_case = list()
for row in page_data:
    if row[0] == '中文':
        continue
    if row[6]:
        cn_finance_case.append(row[6])
    if row[8]:
        en_finance_case.append(row[8])
    if row[10]:
        cn_wallet_case.append(row[10])
    if row[12]:
        en_wallet_case.append(row[12])

page_data = e.read_all_excel('行情资讯')

cn_market_info_case = list()
en_market_info_case = list()
for row in page_data:
    if row[0] == '中文' or row[1] == '问题':
        continue
    if row[1] and row[2]:
        cn_market_info_case.append((str(row[1]), str(row[2])))
    if row[4] and row[5]:
        en_market_info_case.append((str(row[4]), str(row[5])))


@allure.epic("AI小助手")
@allure.feature("AI模型测试")
@allure.severity("normal")
class TestAiAssistant:
    base_url = "http://192.168.10.215:51036/v3/public/question"
    headers = {'language': 'zh-CN'}

    @pytest.mark.skip()
    @allure.story("现货跳转 - 中文")
    @pytest.mark.parametrize("test_input, assert_data", cn_page_case)
    def test_page_spot_cn(self, test_input, assert_data):
        result = get(self.base_url + f'?question={test_input}', headers=self.headers).json()

        if assert_data:
            assert result['code'] == 200
            assert result['success']
            assert result['data']['type'] == 1
            assert result['data']['symbol'] == assert_data
            assert result['data']['redirect'] == 'spot'
            assert result['data']['answer'] is None
        else:
            pass

    @pytest.mark.skip()
    @allure.story("现货跳转 - 英语")
    @pytest.mark.parametrize("test_input, assert_data", en_page_case)
    def test_page_spot_en(self, test_input, assert_data):
        result = get(self.base_url + f'?question={test_input}', headers=self.headers).json()
        if assert_data:
            assert result['code'] == 200
            assert result['success']
            assert result['data']['type'] == 1
            assert result['data']['symbol'] == assert_data
            assert result['data']['redirect'] == 'spot'
            assert result['data']['answer'] is None
        else:
            pass

    @pytest.mark.skip()
    @allure.story("理财跳转 - 中文")
    @pytest.mark.parametrize("test_input", cn_finance_case)
    def test_page_finance_cn(self, test_input):
        result = get(self.base_url + f'?question={test_input}', headers=self.headers).json()
        INFO.logger.info(result)
        assert result['code'] == 200
        assert result['success']
        assert result['data']['type'] == 1
        assert result['data']['symbol'] is None
        assert result['data']['redirect'] == 'financial'
        assert result['data']['answer'] is None

    @pytest.mark.skip()
    @allure.story("理财跳转 - 英语")
    @pytest.mark.parametrize("test_input", en_finance_case)
    def test_page_finance_en(self, test_input):
        result = get(self.base_url + f'?question={test_input}', headers=self.headers).json()
        INFO.logger.info(result)
        assert result['code'] == 200
        assert result['success']
        assert result['data']['type'] == 1
        assert result['data']['symbol'] is None
        assert result['data']['redirect'] == 'financial'
        assert result['data']['answer'] is None

    @pytest.mark.skip()
    @allure.story("WEB3钱包跳转 - 中文")
    @pytest.mark.parametrize("test_input", cn_wallet_case)
    def test_page_wallet_cn(self, test_input):
        result = get(self.base_url + f'?question={test_input}', headers=self.headers).json()
        INFO.logger.info(result)
        assert result['code'] == 200
        assert result['success']
        assert result['data']['type'] == 1
        assert result['data']['symbol'] is None
        assert result['data']['redirect'] == 'wallet'
        assert result['data']['answer'] is None

    @pytest.mark.skip()
    @allure.story("WEB3钱包跳转 - 英语")
    @pytest.mark.parametrize("test_input", en_wallet_case)
    def test_page_wallet_en(self, test_input):
        result = get(self.base_url + f'?question={test_input}', headers=self.headers).json()
        INFO.logger.info(result)
        assert result['code'] == 200
        assert result['success']
        assert result['data']['type'] == 1
        assert result['data']['symbol'] is None
        assert result['data']['redirect'] == 'wallet'
        assert result['data']['answer'] is None

    @allure.story("行情资讯 - 中文")
    @pytest.mark.parametrize("test_input, assert_data", cn_market_info_case)
    def test_market_info_cn(self, test_input, assert_data):
        result = get(self.base_url + f'?question={test_input}', headers=self.headers).json()
        INFO.logger.info(result)
        assert result['code'] == 200
        assert result['success']
        assert result['data']['type'] == 3
        assert result['data']['symbol'] is None
        assert result['data']['redirect'] is None
        assert result['data']['answer'] == assert_data

    @pytest.mark.skip()
    @allure.story("行情资讯 - 英语")
    @pytest.mark.parametrize("test_input, assert_data", en_market_info_case)
    def test_market_info_en(self, test_input, assert_data):
        result = get(self.base_url + f'?question={test_input}', headers=self.headers).json()
        INFO.logger.info(result)
        assert result['code'] == 200
        assert result['success']
        assert result['data']['type'] == 3
        assert result['data']['symbol'] is None
        assert result['data']['redirect'] is None
        assert result['data']['answer'] == assert_data


if __name__ == '__main__':
    pytest.main([
        'test_v3_public_finance_product.py',
        '-s',
        '-W',
        'ignore:Module already imported:pytest.PytestWarning'
    ])
