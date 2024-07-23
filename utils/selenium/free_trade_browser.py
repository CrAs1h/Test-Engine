# _*_ coding: utf-8 _*_
# Time:     2024/1/8 17:18
# Author:   Otter.Lin
# Describe:
import random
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

                _value = Decimal(self.driver.find_element(By.XPATH, xpath_value).text.replace(' ETH', ''))
                _from_address = self.driver.find_element(By.XPATH, xpath_from).text
                _to_address = self.driver.find_element(By.XPATH, xpath_to).text
                _gas = self.driver.find_element(By.XPATH, xpath_gas).text
                _gas = Decimal(_gas.replace(' ETH', ''))
                _height = self.driver.find_element(By.XPATH, xpath_height).text
                _status = self.driver.find_element(By.XPATH, xpath_status).text
                _confirm_num = 1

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

    def erc20(self, is_burns=False) -> TransferInfo:
        while True:
            try:
                if is_burns:
                    xpath_value = '//*[@id="nav_pane_erc20_transfer"]/div/div/span[2]/span[4]'
                    _value = self.driver.find_elements(By.XPATH, xpath_value)[0].text.replace(',', '')
                    xpath_to = '//*[@id="nav_pane_erc20_transfer"]/div/div/span[2]/a[2]'
                    _to_address = self.driver.find_elements(By.XPATH, xpath_to)[0].get_attribute('href').split('=')[1]
                else:
                    xpath_value = '//*[@id="nav_pane_erc20_transfer"]/div/div/span[2]/span[4]'
                    _value = self.driver.find_element(By.XPATH, xpath_value).text.replace(',', '')
                    xpath_to = '//*[@id="nav_pane_erc20_transfer"]/div/div/span[2]/a[2]'
                    _to_address = self.driver.find_element(By.XPATH, xpath_to).get_attribute('href').split('=')[1]
                sleep(self.sleep_time)

                xpath_from = '//*[@id="ContentPlaceHolder1_maintable"]/div[1]/div[7]/div[2]/div/span/a'

                xpath_gas = '//*[@id="ContentPlaceHolder1_spanTxFee"]/div/span[1]'
                xpath_height = '//*[@id="ContentPlaceHolder1_maintable"]/div[1]/div[3]/div[2]/div/span[1]/a'
                xpath_status = '//*[@id="ContentPlaceHolder1_maintable"]/div[1]/div[2]/div[2]/span'

                _from_address = self.driver.find_element(By.XPATH, xpath_from).text
                _gas = self.driver.find_element(By.XPATH, xpath_gas).text
                _gas = Decimal(_gas.replace(' ETH', ''))
                _height = self.driver.find_element(By.XPATH, xpath_height).text
                _status = self.driver.find_element(By.XPATH, xpath_status).text
                _token_name = ''
                _confirm_num = 1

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

    def solana_main(self) -> TransferInfo:
        while True:
            try:
                sleep(self.sleep_time)
                if random.randint(0, 0) == 0:
                    xpath_value = '//*[@id="radix-:r1o:-content-legacy"]/div/div/div[2]/div/div[1]/div[5]/div[1]'
                    xpath_to = '//*[@id="radix-:r1o:-content-legacy"]/div/div/div[2]/div/div[1]/span[2]/span[1]/a'
                    _value = self.driver.find_element(By.XPATH, xpath_value).text.replace(',', '').replace('$', '')
                    _to_address = self.driver.find_element(By.XPATH, xpath_to).get_attribute('href').split('/')[-1]

                xpath_gas = '//*[@id="radix-:r1f:-content-overview"]/div/div[1]/div[6]/div[2]/div'
                xpath_from = '//*[@id="radix-:r1f:-content-overview"]/div/div[1]/div[5]/div[2]/div/div/span/span[1]/a'
                xpath_height = '//*[@id="radix-:r1f:-content-overview"]/div/div[1]/div[2]/div[2]/div/div[1]/div/div/a'
                xpath_status = '//*[@id="radix-:r1f:-content-overview"]/div/div[1]/div[4]/div[2]/div/div/div[1]'
                _from_address = self.driver.find_element(By.XPATH, xpath_from).text
                _gas = self.driver.find_element(By.XPATH, xpath_gas).text.split('SOL')[0].replace(' ', '')
                _height = self.driver.find_element(By.XPATH, xpath_height).text.replace('#', '')
                _status = self.driver.find_element(By.XPATH, xpath_status).text

                _token_name = ''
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

    def solana(self, is_burns=False) -> TransferInfo:
        while True:
            try:

                sleep(self.sleep_time)
                if is_burns:
                    if random.randint(0, 1) == 0:
                        xpath_value = '//*[@id="radix-:r1o:-content-legacy"]/div/div[2]/div[2]/div/div[1]/div[5]/div[1]'
                        xpath_to = '//*[@id="radix-:r1o:-content-legacy"]/div/div[2]/div[2]/div/div[1]/span[2]/span[1]/a'
                        _value = self.driver.find_element(By.XPATH, xpath_value).text.replace(',', '').replace('$', '')
                        _to_address = self.driver.find_element(By.XPATH, xpath_to).get_attribute('href').split('/')[-1]
                    else:
                        xpath_to = '//*[@id="radix-:r1o:-content-legacy"]/div/div/div[2]/div/div[1]/span[2]/span[1]/a'
                        xpath_value = '//*[@id="radix-:r1o:-content-legacy"]/div/div/div[2]/div/div[1]/div[5]/div[1]'
                        _value = self.driver.find_element(By.XPATH, xpath_value).text.replace(',', '')
                        _to_address = self.driver.find_element(By.XPATH, xpath_to).get_attribute('href').split('/')[-1]
                    xpath_from = '//*[@id="radix-:r1f:-content-overview"]/div/div[1]/div[5]/div[2]/div/div/span/span[1]/a'
                    _from_address = self.driver.find_element(By.XPATH, xpath_from).text
                    xpath_gas = '//*[@id="radix-:r1f:-content-overview"]/div/div[1]/div[6]/div[2]/div'
                    _gas = self.driver.find_element(By.XPATH, xpath_gas).text.split('SOL')[0].replace(' ', '')
                    xpath_height = '//*[@id="radix-:r1f:-content-overview"]/div/div[1]/div[2]/div[2]/div/div[1]/div/div/a'
                    _height = self.driver.find_element(By.XPATH, xpath_height).text.replace('#', '')
                    xpath_status = '//*[@id="radix-:r1f:-content-overview"]/div/div[1]/div[4]/div[2]/div/div/div[1]'
                    _status = self.driver.find_element(By.XPATH, xpath_status).text

                else:

                    if random.randint(0, 1) == 0:
                        xpath_value = '//*[@id="radix-:r1o:-content-legacy"]/div/div[2]/div[2]/div/div[1]/div[5]/div[1]'
                        xpath_to = '//*[@id="radix-:r1o:-content-legacy"]/div/div[2]/div[2]/div/div[1]/span[2]/span[1]/a'
                        _value = self.driver.find_element(By.XPATH, xpath_value).text.replace(',', '').replace('$', '')
                        _to_address = self.driver.find_element(By.XPATH, xpath_to).get_attribute('href').split('/')[-1]
                    else:
                        xpath_to = '//*[@id="radix-:r1o:-content-legacy"]/div/div/div[2]/div/div[1]/span[2]/span[1]/a'
                        xpath_value = '//*[@id="radix-:r1o:-content-legacy"]/div/div/div[2]/div/div[1]/div[5]/div[1]'
                        _value = self.driver.find_element(By.XPATH, xpath_value).text.replace(',', '')
                        _to_address = self.driver.find_element(By.XPATH, xpath_to).get_attribute('href').split('/')[-1]

                    xpath_gas = '//*[@id="radix-:r1f:-content-overview"]/div/div[1]/div[6]/div[2]/div'
                    xpath_from = '//*[@id="radix-:r1f:-content-overview"]/div/div[1]/div[5]/div[2]/div/div/span/span[1]/a'
                    xpath_height = '//*[@id="radix-:r1f:-content-overview"]/div/div[1]/div[2]/div[2]/div/div[1]/div/div/a'
                    xpath_status = '//*[@id="radix-:r1f:-content-overview"]/div/div[1]/div[4]/div[2]/div/div/div[1]'
                    _from_address = self.driver.find_element(By.XPATH, xpath_from).text
                    _gas = self.driver.find_element(By.XPATH, xpath_gas).text.split('SOL')[0].replace(' ', '')
                    _height = self.driver.find_element(By.XPATH, xpath_height).text.replace('#', '')
                    _status = self.driver.find_element(By.XPATH, xpath_status).text

                _token_name = ''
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
    # url = 'https://solscan.io/tx/4tQ2p54HUsEaVaKNUZXn9d81UbWhzGBLagMh1C8EBrDFeadDfYV2AunZPNiun2HSQWZu2pKvxHGb9fEvyDA5X2iB'
    # url = 'https://solscan.io/tx/4CZSVQUkKAwrxK5zPMF1Qfas7sUSwbVrJeo7LLsVgCesLALFozR65rDm9nifzpCMiSB86Hft2ADQ8EmNFonYbKp2'
    # url = 'https://etherscan.io/tx/0x6b37e11fda6dbfc969051b37e5ca8c0fbb862af6e83f5043efe074e52a6f16be'
    # url = 'https://etherscan.io/tx/0xaca6a81926ff8505e5f85d9df01ec6bdba1d412842fd5e1c9297be24419945ae'
    url = 'https://etherscan.io/tx/0x14699ad72f397fe36366210333bb89bceb5556ffadf58b4f4ae9ad5f9d431026'
    c = BlockchainBrowser(url)

    f = c.erc20(is_burns=True)
    while True:
        # 循环内做确认中的状态断言
        transactions = next(f)
        value = transactions.value
        gas = transactions.gas
        from_address = transactions.from_address
        to_address = transactions.to_address

        if transactions.status:
            break
        sleep(2)

    print(transactions.__dict__)
