# _*_ coding: utf-8 _*_
# Time:     2024/1/8 17:18
# Author:   Otter.Lin
# Describe:
from decimal import Decimal
from time import sleep

from selenium.common.exceptions import NoSuchElementException, StaleElementReferenceException
from selenium.webdriver.common.by import By

from utils.logging.log_decorator import INFO
from utils.selenium.driver import Driver


class TransferInfo:
    def __init__(self, _token_name: str = '', _value: Decimal = Decimal('0'), _from_address: str = '',
                 _to_address: str = '',
                 _gas: Decimal = Decimal('0'), _status: bool = False, _height: int = 0, _confirm_num: int = 0):
        self.value = _value
        self.from_address = _from_address
        self.to_address = _to_address
        self.gas = _gas
        self.status = _status
        self.height = _height
        self.token_name = _token_name
        self.confirm_num = _confirm_num


class BlockchainBrowser:
    def __init__(self, _url):
        self.driver = Driver(_url).get_driver()
        # 有些浏览器是渲染完页面通过JS加载数据，需要等待数据加载完成
        self.url = _url
        self.sleep_time = 10

    def erc20_main(self) -> TransferInfo:
        while True:
            try:
                sleep(self.sleep_time)
                xpath_value = '//*[@id="ContentPlaceHolder1_spanValue"]/div/span[1]'
                xpath_from = '//*[@id="ContentPlaceHolder1_maintable"]/div[1]/div[7]/div[2]/div/span/a'
                xpath_to = '//*[@id="ContentPlaceHolder1_maintable"]/div[1]/div[8]/div[2]/div/span/a'
                xpath_gas = '//*[@id="ContentPlaceHolder1_spanTxFee"]/div/span[1]'
                xpath_height = '//*[@id="ContentPlaceHolder1_maintable"]/div[1]/div[3]/div[2]/div/span[1]/a'
                xpath_status = '//*[@id="ContentPlaceHolder1_maintable"]/div[1]/div[2]/div[2]/span'
                xpath_confirm_num = '//*[@id="ContentPlaceHolder1_maintable"]/div[1]/div[3]/div[2]/div/span[2]'

                _value = Decimal(self.driver.find_element(By.XPATH, xpath_value).text.replace(' ETH', ''))
                _from_address = self.driver.find_element(By.XPATH, xpath_from).text
                _to_address = self.driver.find_element(By.XPATH, xpath_to).text
                _gas = self.driver.find_element(By.XPATH, xpath_gas).text
                _gas = Decimal(_gas.replace(' ETH', ''))
                _height = self.driver.find_element(By.XPATH, xpath_height).text
                _status = self.driver.find_element(By.XPATH, xpath_status).text
                _confirm_num = self.driver.find_element(By.XPATH, xpath_confirm_num).text.replace(
                    ' Block Confirmations', '').replace(' Block Confirmation', '')

                if _status == 'Success':
                    _status = True
                else:
                    _status = False

                yield TransferInfo("", _value, _from_address, _to_address, _gas, _status, _height,
                                   _confirm_num)

            except (NoSuchElementException, StaleElementReferenceException):
                INFO.logger.warning('链上交易处理中...')
                yield TransferInfo()
            self.driver.refresh()

    def erc20(self) -> TransferInfo:
        while True:
            try:
                sleep(self.sleep_time)
                xpath_value = '//*[@id="nav_pane_erc20_transfer"]/div/div/span[2]/span[4]'
                xpath_from = '//*[@id="ContentPlaceHolder1_maintable"]/div[1]/div[7]/div[2]/div/span/a'
                xpath_to = '//*[@id="nav_pane_erc20_transfer"]/div/div/span[2]/a[2]'
                xpath_gas = '//*[@id="ContentPlaceHolder1_spanTxFee"]/div/span[1]'
                xpath_height = '//*[@id="ContentPlaceHolder1_maintable"]/div[1]/div[3]/div[2]/div/span[1]/a'
                xpath_status = '//*[@id="ContentPlaceHolder1_maintable"]/div[1]/div[2]/div[2]/span'
                xpath_token_name = '//*[@id="nav_pane_erc20_transfer"]/div/div/span[2]/a[3]/span[2]/span'
                xpath_confirm_num = '//*[@id="ContentPlaceHolder1_maintable"]/div[1]/div[3]/div[2]/div/span[2]'

                _value = self.driver.find_element(By.XPATH, xpath_value).text.replace(',', '')
                _from_address = self.driver.find_element(By.XPATH, xpath_from).text
                _to_address = self.driver.find_element(By.XPATH, xpath_to).get_attribute('href').split('=')[1]
                _gas = self.driver.find_element(By.XPATH, xpath_gas).text
                _gas = Decimal(_gas.replace(' ETH', ''))
                _height = self.driver.find_element(By.XPATH, xpath_height).text
                _status = self.driver.find_element(By.XPATH, xpath_status).text
                _token_name = self.driver.find_element(By.XPATH, xpath_token_name).text
                _confirm_num = self.driver.find_element(By.XPATH, xpath_confirm_num).text.replace(
                    ' Block Confirmations', '')

                if _status == 'Success':
                    _status = True
                else:
                    _status = False

                yield TransferInfo(_token_name, _value, _from_address, _to_address, _gas, _status, _height,
                                   _confirm_num)

            except (NoSuchElementException, StaleElementReferenceException):
                INFO.logger.warning('链上交易处理中...')
                yield TransferInfo()
            self.driver.refresh()

    def bep20_main(self) -> TransferInfo:
        while True:
            try:
                sleep(self.sleep_time)
                xpath_value = '//*[@id="ContentPlaceHolder1_spanValue"]/div/span[1]'
                xpath_from = '//*[@id="ContentPlaceHolder1_maintable"]/div[1]/div[7]/div[2]/div/span/a'
                xpath_to = '//*[@id="ContentPlaceHolder1_maintable"]/div[1]/div[8]/div[2]/div/span/a'
                xpath_gas = '//*[@id="ContentPlaceHolder1_spanTxFee"]/div/span[1]'
                xpath_height = '//*[@id="ContentPlaceHolder1_maintable"]/div[1]/div[3]/div[2]/div/span[1]/a'
                xpath_status = '//*[@id="ContentPlaceHolder1_maintable"]/div[1]/div[2]/div[2]/span'
                xpath_confirm_num = '//*[@id="ContentPlaceHolder1_maintable"]/div[1]/div[3]/div[2]/div/span[2]'

                _value = self.driver.find_element(By.XPATH, xpath_value).text.replace(' BNB', '')
                _from_address = self.driver.find_element(By.XPATH, xpath_from).text
                _to_address = self.driver.find_element(By.XPATH, xpath_to).text
                _gas = self.driver.find_element(By.XPATH, xpath_gas).text
                _gas = Decimal(_gas.replace(' BNB', ''))
                _height = self.driver.find_element(By.XPATH, xpath_height).text
                _status = self.driver.find_element(By.XPATH, xpath_status).text
                _confirm_num = self.driver.find_element(By.XPATH, xpath_confirm_num).text.replace(
                    ' Block Confirmations', '').replace(
                    ' Block Confirmation', '')

                if _status == 'Success':
                    _status = True
                else:
                    _status = False

                yield TransferInfo('', _value, _from_address, _to_address, _gas, _status, _height,
                                   _confirm_num)

            except (NoSuchElementException, StaleElementReferenceException):
                INFO.logger.warning('链上交易处理中...')
                yield TransferInfo()
            self.driver.refresh()

    def bep20(self, is_burns) -> TransferInfo:
        while True:
            try:
                sleep(self.sleep_time)
                xpath_value = '//*[@id="nav_pane_erc20_transfer"]/div/div/span[2]/span[4]'
                xpath_from = '//*[@id="ContentPlaceHolder1_maintable"]/div[1]/div[7]/div[2]/div/span/a'
                xpath_to = '//*[@id="nav_pane_erc20_transfer"]/div/div/span[2]/a[2]'
                xpath_gas = '//*[@id="ContentPlaceHolder1_spanTxFee"]/div/span[1]'
                xpath_height = '//*[@id="ContentPlaceHolder1_maintable"]/div[1]/div[3]/div[2]/div/span[1]/a'
                xpath_status = '//*[@id="ContentPlaceHolder1_maintable"]/div[1]/div[2]/div[2]/span'
                xpath_confirm_num = '//*[@id="ContentPlaceHolder1_maintable"]/div[1]/div[3]/div[2]/div/span[2]'

                if is_burns:
                    xpath_token_name = '//*[@id="nav_pane_erc20_transfer"]/div/div[1]/span[2]/a[3]/span/span[2]/span'
                    _to_address = self.driver.find_elements(By.XPATH, xpath_to)[1].get_attribute('href').split('=')[1]
                    _value = self.driver.find_elements(By.XPATH, xpath_value)[1].text.replace(',', '')
                else:
                    xpath_token_name = '//*[@id="wrapperContent"]/div/div/span[3]/span/a'
                    _to_address = self.driver.find_element(By.XPATH, xpath_to).get_attribute('href').split('=')[1]
                    _value = self.driver.find_element(By.XPATH, xpath_value).text.replace(',', '')

                _from_address = self.driver.find_element(By.XPATH, xpath_from).text
                _gas = self.driver.find_element(By.XPATH, xpath_gas).text
                _gas = Decimal(_gas.replace(' BNB', ''))
                _height = self.driver.find_element(By.XPATH, xpath_height).text
                _status = self.driver.find_element(By.XPATH, xpath_status).text
                _token_name = self.driver.find_element(By.XPATH, xpath_token_name).text
                _confirm_num = self.driver.find_element(By.XPATH, xpath_confirm_num).text.replace(
                    ' Block Confirmations', '').replace(
                    ' Block Confirmation', '')

                if _status == 'Success':
                    _status = True
                else:
                    _status = False

                yield TransferInfo(_token_name, _value, _from_address, _to_address, _gas, _status, _height,
                                   _confirm_num)

            except (NoSuchElementException, StaleElementReferenceException):
                INFO.logger.warning('链上交易处理中...')
                yield TransferInfo()
            self.driver.refresh()

    def solnan(self) -> TransferInfo:
        while True:
            try:
                sleep(self.sleep_time)
                xpath_value = '//*[@id="radix-:re:-content-legacy"]/div/div/div[2]/div/div[1]/div[5]/div[1]'
                xpath_from = '//*[@id="radix-:re:-content-legacy"]/div/div/div[2]/div/div[1]/span[1]/span[1]/a'
                xpath_to = '//*[@id="radix-:re:-content-legacy"]/div/div/div[2]/div/div[1]/span[2]/span[1]/a'
                xpath_gas = '//*[@id="radix-:r5:-content-overview"]/div/div[1]/div[6]/div[2]/div'
                xpath_height = '//*[@id="radix-:r5:-content-overview"]/div/div[1]/div[2]/div[2]/div/div[1]/div/div/a'
                xpath_status = '//*[@id="radix-:r5:-content-overview"]/div/div[1]/div[4]/div[2]/div/div/div[1]'
                xpath_token_name = '//*[@id="radix-:re:-content-legacy"]/div/div/div[2]/div/div[1]/div[5]/div[3]/a/div/div[2]/div/div'
                xpath_confirm_num = ''

                _value = self.driver.find_element(By.XPATH, xpath_value).text.replace(',', '')
                _from_address = self.driver.find_element(By.XPATH, xpath_from).get_attribute('href').split('/')[-1]
                _to_address = self.driver.find_element(By.XPATH, xpath_to).get_attribute('href').split('/')[-1]
                _gas = self.driver.find_element(By.XPATH, xpath_gas).text.split('SOL')[0].replace(' ', '')
                _height = self.driver.find_element(By.XPATH, xpath_height).text.replace('#', '')
                _status = self.driver.find_element(By.XPATH, xpath_status).text
                _token_name = self.driver.find_element(By.XPATH, xpath_token_name).text
                _confirm_num = 10

                if _status == 'Success':
                    _status = True
                else:
                    _status = False

                yield TransferInfo(_token_name, _value, _from_address, _to_address, _gas, _status, _height,
                                   _confirm_num)

            except (NoSuchElementException, StaleElementReferenceException):
                INFO.logger.warning('链上交易处理中...')
                yield TransferInfo()
            self.driver.refresh()


def __del__(self):
    self.driver.quit()


if __name__ == '__main__':
    url = 'https://etherscan.io/tx/0xd15432e747d762b28b2b53a79848919e1d348876b67725679028539cf7183ac1'
    url = 'https://etherscan.io/tx/0x94f1598e95223bf67a282b2bc247943ceda914af76d2fef63aaa4e1af778f28c'
    url = 'https://bscscan.com/tx/0xd95de04de45ae707acc44cda09515fc62178262313e456bfbafa54246d8f389d'
    url = 'https://bscscan.com/tx/0x8c75c486cf3676c6639c744fbf7290dcb9b1278c469b98c993a0f55bb3d2d17a'
    # url = 'https://solscan.io/tx/5g2ZTekLk3CVuS7Pn4hu5dCdWHUHiqcuZ8z6xQExEAvjT4noy1meHU7Fsy1hhQghRzdJ6t18kXWwWFb469C6BqzZ'
    c = BlockchainBrowser(url)

    f = c.bep20(is_burns=True)
    while True:
        # 循环内做确认中的状态断言
        transactions = next(f)
        value = transactions.value
        gas = transactions.gas
        from_address = transactions.from_address
        to_address = transactions.to_address

        if transactions.status:
            break
        sleep(5)

    print(transactions.__dict__)
