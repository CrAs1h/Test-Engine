# _*_ coding: utf-8 _*_
# Time:     2024/1/8 17:18
# Author:   Otter.Lin
# Describe:
from time import sleep
from decimal import Decimal

from selenium.webdriver.common.by import By
from selenium.common.exceptions import NoSuchElementException, StaleElementReferenceException
from utils.selenium.driver import Driver
from utils.logging.log_decorator import INFO


class TransferInfo:
    def __init__(self, _value: Decimal = Decimal('0'), _from_address: str = '', _to_address: str = '',
                 _gas: Decimal = Decimal('0'), _status: bool = False, _height: int = 0):
        self.value = _value
        self.from_address = _from_address
        self.to_address = _to_address
        self.gas = _gas
        self.status = _status
        self.height = _height


class BlockchainBrowser:
    def __init__(self, _url):
        self.driver = Driver(_url).get_driver()
        # 有些浏览器是渲染完页面通过JS加载数据，需要等待数据加载完成
        self.url = _url
        self.sleep_time = 10

    def polygon(self, is_token: bool = False) -> TransferInfo:
        while True:
            try:
                sleep(self.sleep_time)
                if is_token:
                    xpath_value = '//*[@id="wrapperContent"]/div/div/span[2]'
                    xpath_from = '//*[@id="ContentPlaceHolder1_maintable"]/div[1]/div[7]/div[2]/div/span/a'
                    xpath_to = '//*[@id="nav_pane_erc20_transfer"]/div/div/span[2]/a[2]'
                    xpath_gas = '//*[@id="ContentPlaceHolder1_spanTxFee"]/div/span[1]'
                    xpath_height = '//*[@id="ContentPlaceHolder1_maintable"]/div[1]/div[3]/div[2]/div/span[1]/a'
                    xpath_status = '//*[@id="ContentPlaceHolder1_maintable"]/div[1]/div[2]/div[2]/span'

                    _value = self.driver.find_element(By.XPATH, xpath_value).text
                    _from_address = self.driver.find_element(By.XPATH, xpath_from).text
                    _to_address = self.driver.find_element(By.XPATH, xpath_to).get_attribute('href')
                    _to_address = _to_address.split('/')[-1].split('?')[1][2:]
                    _gas = self.driver.find_element(By.XPATH, xpath_gas).text
                    _gas = Decimal(_gas.replace(' MATIC', ''))
                    _height = self.driver.find_element(By.XPATH, xpath_height).text
                    _status = self.driver.find_element(By.XPATH, xpath_status).text

                else:

                    xpath_value = '//*[@id="wrapperContent"]/div/div/span[2]'
                    xpath_from = '//*[@id="ContentPlaceHolder1_maintable"]/div[1]/div[7]/div[2]/div/span/a'
                    xpath_to = '//*[@id="ContentPlaceHolder1_maintable"]/div[1]/div[8]/div[2]/div/span/a'
                    xpath_gas = '//*[@id="ContentPlaceHolder1_spanTxFee"]/div/span[1]'
                    xpath_height = '//*[@id="ContentPlaceHolder1_maintable"]/div[1]/div[3]/div[2]/div/span[1]/a'
                    xpath_status = '//*[@id="ContentPlaceHolder1_maintable"]/div[1]/div[2]/div[2]/span'

                    _value = self.driver.find_element(By.XPATH, xpath_value).text
                    _from_address = self.driver.find_element(By.XPATH, xpath_from).text
                    _to_address = self.driver.find_element(By.XPATH, xpath_to).text
                    _gas = self.driver.find_element(By.XPATH, xpath_gas).text
                    _gas = Decimal(_gas.replace(' MATIC', ''))
                    _height = self.driver.find_element(By.XPATH, xpath_height).text
                    _status = self.driver.find_element(By.XPATH, xpath_status).text

                if _status == 'Success':
                    _status = True
                else:
                    _status = False

                yield TransferInfo(_value, _from_address, _to_address, _gas, _status, _height)

            except (NoSuchElementException, StaleElementReferenceException):
                INFO.logger.warning('链上交易处理中...')
                yield TransferInfo()

            self.driver.refresh()

    def avalanchec(self, is_token: bool = False) -> TransferInfo:
        while True:
            try:
                # 可能出现页面自动刷新的情况，这边等他刷新完
                sleep(self.sleep_time)
                if is_token:
                    xpath_value = '//*[@id="__next"]/div/div/div/div/div[2]/div/div[2]/div[8]/div[2]/ul/li/div/span[4]'
                    xpath_from = '//*[@id="__next"]/div/div/div/div/div[2]/div/div[2]/div[6]/div[2]/div/a/span[2]'
                    xpath_to = '//*[@id="__next"]/div/div/div/div/div[2]/div/div[2]/div[8]/div[2]/ul/li/div/a[2]'
                    xpath_gas = '//*[@id="__next"]/div/div/div/div/div[2]/div/div[2]/div[10]/div[2]/span/span'
                    xpath_status = '//*[@id="__next"]/div/div/div/div/div[2]/div/div[2]/div[3]/div[2]/span'
                    xpath_height = '//*[@id="__next"]/div/div/div/div/div[2]/div/div[2]/div[4]/div[2]/a/span'

                    _value = self.driver.find_element(By.XPATH, xpath_value).text
                    _value = Decimal(_value.split(' ')[0])
                    _from_address = self.driver.find_element(By.XPATH, xpath_from).text
                    _to_address = self.driver.find_element(By.XPATH, xpath_to).get_attribute('href')
                    _to_address = _to_address.split('/')[-1]
                    _gas = self.driver.find_element(By.XPATH, xpath_gas).text
                    _gas = Decimal(_gas.split(' ')[0])
                    _status = self.driver.find_element(By.XPATH, xpath_status).text
                    _height = self.driver.find_element(By.XPATH, xpath_height).text
                else:
                    xpath_value = '//*[@id="__next"]/div/div/div/div/div[2]/div/div[2]/div[9]/div[2]/span'
                    xpath_from = '//*[@id="__next"]/div/div/div/div/div[2]/div/div[2]/div[7]/div[2]/div/a/span[2]'
                    xpath_to = '//*[@id="__next"]/div/div/div/div/div[2]/div/div[2]/div[8]/div[2]/div/div/div/a/span'
                    xpath_gas = '//*[@id="__next"]/div/div/div/div/div[2]/div/div[2]/div[10]/div[2]/span/span'
                    xpath_status = '//*[@id="__next"]/div/div/div/div/div[2]/div/div[2]/div[3]/div[2]/span'
                    xpath_height = '//*[@id="__next"]/div/div/div/div/div[2]/div/div[2]/div[4]/div[2]/a/span'

                    _value = self.driver.find_element(By.XPATH, xpath_value).text
                    _value = Decimal(_value.split(' ')[0])
                    _from_address = self.driver.find_element(By.XPATH, xpath_from).text
                    _to_address = self.driver.find_element(By.XPATH, xpath_to).text
                    _gas = self.driver.find_element(By.XPATH, xpath_gas).text
                    _gas = Decimal(_gas.split(' ')[0])
                    _status = self.driver.find_element(By.XPATH, xpath_status).text
                    _height = self.driver.find_element(By.XPATH, xpath_height).text

                if _status == 'Success':
                    _status = True
                else:
                    _status = False

                yield TransferInfo(_value, _from_address, _to_address, _gas, _status)

            except (NoSuchElementException, StaleElementReferenceException):
                INFO.logger.warning('链上交易处理中...')
                yield TransferInfo()

            self.driver.refresh()

    def oort(self, is_token: bool = False) -> TransferInfo:
        while True:
            try:
                # 可能出现页面自动刷新的情况，这边等他刷新完
                sleep(self.sleep_time)
                if is_token:
                    xpath_value = ''
                    xpath_from = ''
                    xpath_to = ''
                    xpath_gas = ''
                    xpath_status = ''
                    xpath_height = ''

                    _value = self.driver.find_element(By.XPATH, xpath_value).text
                    _value = Decimal(_value.split(' ')[0])
                    _from_address = self.driver.find_element(By.XPATH, xpath_from).text
                    _to_address = self.driver.find_element(By.XPATH, xpath_to).text
                    _gas = self.driver.find_element(By.XPATH, xpath_gas).text
                    _gas = Decimal(_gas.split(' ')[0])
                    _status = self.driver.find_element(By.XPATH, xpath_status).text
                    _height = self.driver.find_element(By.XPATH, xpath_height).text
                    _height = int(_height.replace(',', ''))

                else:

                    xpath_value = '//*[@id="rc-tabs-0-panel-#/overview"]/div/div/div[10]/div/div[2]/div/span'
                    xpath_from = '//*[@id="rc-tabs-0-panel-#/overview"]/div/div/div[7]/div/div[2]/div/a'
                    xpath_to = '//*[@id="rc-tabs-0-panel-#/overview"]/div/div/div[8]/div/div[2]/div/a'
                    xpath_gas = '//*[@id="rc-tabs-0-panel-#/overview"]/div/div/div[11]/div/div[2]/div/span'
                    xpath_status = '//*[@id="rc-tabs-0-panel-#/overview"]/div/div/div[2]/div/div[2]/div/span'
                    xpath_height = '//*[@id="rc-tabs-0-panel-#/overview"]/div/div/div[5]/div/div[2]/div/span'

                    _value = self.driver.find_element(By.XPATH, xpath_value).text
                    _value = Decimal(_value.split(' ')[0])
                    _from_address = self.driver.find_element(By.XPATH, xpath_from).text
                    _to_address = self.driver.find_element(By.XPATH, xpath_to).text
                    _gas = self.driver.find_element(By.XPATH, xpath_gas).text
                    _gas = Decimal(_gas.split(' ')[0])
                    _status = self.driver.find_element(By.XPATH, xpath_status).text
                    _height = self.driver.find_element(By.XPATH, xpath_height).text
                    _height = int(_height.replace(',', ''))

                if _status == 'Success':
                    _status = True
                else:
                    _status = False

                yield TransferInfo(_value, _from_address, _to_address, _gas, _status, _height)

            except (NoSuchElementException, StaleElementReferenceException):
                INFO.logger.warning('链上交易处理中...')
                yield TransferInfo()

            self.driver.refresh()

    def octa(self, is_token: bool = False) -> TransferInfo:
        while True:
            try:
                # 可能出现页面自动刷新的情况，这边等他刷新完
                sleep(self.sleep_time)
                if is_token:
                    xpath_value = ''
                    xpath_from = ''
                    xpath_to = ''
                    xpath_gas = ''
                    xpath_status = ''
                    xpath_height = ''

                    _value = self.driver.find_element(By.XPATH, xpath_value).text
                    _from_address = self.driver.find_element(By.XPATH, xpath_from).text
                    _to_address = self.driver.find_element(By.XPATH, xpath_to).get_attribute('href')
                    _gas = self.driver.find_element(By.XPATH, xpath_gas).text
                    _status = self.driver.find_element(By.XPATH, xpath_status).text
                    _height = self.driver.find_element(By.XPATH, xpath_height).text

                else:

                    xpath_value = '/html/body/div[1]/main/section/section/div[1]/div/div/div/dl[8]/dd'
                    xpath_from = '/html/body/div[1]/main/section/section/div[1]/div/div/div/dl[6]/dd/a/span/span[1]'
                    xpath_to = '/html/body/div[1]/main/section/section/div[1]/div/div/div/dl[7]/dd/a/span/span[1]'
                    xpath_gas = '/html/body/div[1]/main/section/section/div[1]/div/div/div/dl[9]/dd'
                    xpath_status = '/html/body/div[1]/main/section/section/div[1]/div/div/div/dl[2]/dd/span'
                    xpath_height = '/html/body/div[1]/main/section/section/div[1]/div/div/div/dl[4]/dd/a'

                    _value = self.driver.find_element(By.XPATH, xpath_value).text
                    temp = _value.replace(' ', '')
                    octa_index = temp.index('OCTA')
                    _value = temp[0:octa_index]

                    _from_address = self.driver.find_element(By.XPATH, xpath_from).text
                    _to_address = self.driver.find_element(By.XPATH, xpath_to).text
                    _gas = self.driver.find_element(By.XPATH, xpath_gas).text
                    temp = _gas.replace(' ', '')
                    octa_index = temp.index('OCTA')
                    _gas = temp[0:octa_index]

                    _status = self.driver.find_element(By.XPATH, xpath_status).text
                    _height = self.driver.find_element(By.XPATH, xpath_height).text

                if _status == 'Success':
                    _status = True
                else:
                    _status = False

                yield TransferInfo(_value, _from_address, _to_address, _gas, _status, _height)

            except (NoSuchElementException, StaleElementReferenceException):
                INFO.logger.warning('链上交易处理中...')
                yield TransferInfo()

            self.driver.refresh()

    def xana(self, is_token: bool = False) -> TransferInfo:
        while True:
            try:
                # 可能出现页面自动刷新的情况，这边等他刷新完
                sleep(self.sleep_time)
                if is_token:
                    xpath_value = ''
                    xpath_from = ''
                    xpath_to = ''
                    xpath_gas = ''
                    xpath_status = ''
                    xpath_height = ''

                    _value = self.driver.find_element(By.XPATH, xpath_value).text
                    _from_address = self.driver.find_element(By.XPATH, xpath_from).text
                    _to_address = self.driver.find_element(By.XPATH, xpath_to).get_attribute('href')
                    _gas = self.driver.find_element(By.XPATH, xpath_gas).text
                    _status = self.driver.find_element(By.XPATH, xpath_status).text
                    _height = self.driver.find_element(By.XPATH, xpath_height).text

                else:

                    xpath_value = '/html/body/div[1]/main/section/section/div[1]/div/div/div/dl[8]/dd'
                    xpath_from = '/html/body/div[1]/main/section/section/div[1]/div/div/div/dl[6]/dd/a/span/span[1]'
                    xpath_to = '/html/body/div[1]/main/section/section/div[1]/div/div/div/dl[7]/dd/a/span/span[1]'
                    xpath_gas = '/html/body/div[1]/main/section/section/div[1]/div/div/div/dl[9]/dd'
                    xpath_status = '/html/body/div[1]/main/section/section/div[1]/div/div/div/dl[2]/dd/span'
                    xpath_height = '/html/body/div[1]/main/section/section/div[1]/div/div/div/dl[4]/dd/a'

                    _value = self.driver.find_element(By.XPATH, xpath_value).text
                    _value = _value.replace(' ', '').replace('XETA', '')

                    _from_address = self.driver.find_element(By.XPATH, xpath_from).text
                    _to_address = self.driver.find_element(By.XPATH, xpath_to).text
                    _gas = self.driver.find_element(By.XPATH, xpath_gas).text
                    _gas = _gas.replace(' ', '').replace('XETA', '')

                    _status = self.driver.find_element(By.XPATH, xpath_status).text.replace(' ', '')
                    _height = self.driver.find_element(By.XPATH, xpath_height).text

                if _status == 'Success':
                    _status = True
                else:
                    _status = False

                yield TransferInfo(_value, _from_address, _to_address, _gas, _status, _height)

            except (NoSuchElementException, StaleElementReferenceException):
                INFO.logger.warning('链上交易处理中...')
                yield TransferInfo()

            self.driver.refresh()

    def akash(self, is_token: bool = False) -> TransferInfo:
        while True:
            try:
                # 可能出现页面自动刷新的情况，这边等他刷新完
                sleep(self.sleep_time)
                if is_token:
                    xpath_value = ''
                    xpath_from = ''
                    xpath_to = ''
                    xpath_gas = ''
                    xpath_status = ''
                    xpath_height = ''

                    _value = self.driver.find_element(By.XPATH, xpath_value).text
                    _from_address = self.driver.find_element(By.XPATH, xpath_from).text
                    _to_address = self.driver.find_element(By.XPATH, xpath_to).get_attribute('href')
                    _gas = self.driver.find_element(By.XPATH, xpath_gas).text
                    _status = self.driver.find_element(By.XPATH, xpath_status).text
                    _height = self.driver.find_element(By.XPATH, xpath_height).text

                else:

                    xpath_value = '//*[@id="__next"]/div[1]/div[1]/div[3]/div[3]/div/span/div[2]/div[2]/div/div/div/div/div/div/span/p/b'
                    xpath_from = '//*[@id="__next"]/div[1]/div[1]/div[3]/div[3]/div/span/div[2]/div[2]/div/div/div/div/div/div/span/p/a[1]'
                    xpath_to = '//*[@id="__next"]/div[1]/div[1]/div[3]/div[3]/div/span/div[2]/div[2]/div/div/div/div/div/div/span/p/a[2]'
                    xpath_gas = '//*[@id="__next"]/div[1]/div[1]/div[3]/div[3]/div/span/div[1]/div[5]/p[2]'
                    xpath_status = '//*[@id="__next"]/div[1]/div[1]/div[3]/div[3]/div/span/div[1]/div[7]/div/span/span'
                    xpath_height = '//*[@id="__next"]/div[1]/div[1]/div[3]/div[3]/div/span/div[1]/div[3]/div/a'

                    _value = self.driver.find_element(By.XPATH, xpath_value).text
                    _value = _value.replace(' ', '').replace('AKT', '')

                    _from_address = self.driver.find_element(By.XPATH, xpath_from).text
                    _to_address = self.driver.find_element(By.XPATH, xpath_to).text
                    _gas = self.driver.find_element(By.XPATH, xpath_gas).text
                    _gas = _gas.replace(' ', '').replace('AKT', '')

                    _status = self.driver.find_element(By.XPATH, xpath_status).text.replace(' ', '')
                    _height = self.driver.find_element(By.XPATH, xpath_height).text
                    _height = _height.replace(',', '')

                if _status == 'Success':
                    _status = True
                else:
                    _status = False

                yield TransferInfo(_value, _from_address, _to_address, _gas, _status, _height)

            except (NoSuchElementException, StaleElementReferenceException):
                INFO.logger.warning('链上交易处理中...')
                yield TransferInfo()

            self.driver.refresh()

    def solana(self, is_token: bool = False) -> TransferInfo:
        while True:
            try:
                # 可能出现页面自动刷新的情况，这边等他刷新完
                sleep(self.sleep_time)
                if is_token:
                    xpath_value = '//*[@id="ix-4"]/div[2]/table/tbody/tr[2]/td[2]'
                    xpath_from = '//*[@id="ix-1"]/div[2]/table/tbody/tr[3]/td[2]/div[1]/span[2]/a'
                    xpath_to = ''
                    xpath_gas = '/html/body/div[3]/div[3]/div[2]/div[2]/table/tbody/tr[8]/td[2]/span/span'
                    xpath_status = '/html/body/div[3]/div[3]/div[2]/div[2]/table/tbody/tr[2]/td[2]/h3/span'
                    xpath_height = '/html/body/div[3]/div[3]/div[2]/div[2]/table/tbody/tr[6]/td[2]/span/a'

                    _value = self.driver.find_element(By.XPATH, xpath_value).text.replace(' BONK', '')
                    _from_address = self.driver.find_element(By.XPATH, xpath_from).text
                    # _to_address = self.driver.find_element(By.XPATH, xpath_to)
                    _to_address = '2huzxeb1MBJy31vMx6AQPJkaHVhwj4HWsc4QareoYNf5'
                    _gas = self.driver.find_element(By.XPATH, xpath_gas).text
                    _status = self.driver.find_element(By.XPATH, xpath_status).text
                    _height = self.driver.find_element(By.XPATH, xpath_height).text

                else:
                    xpath_value = '//*[@id="ix-3"]/div[2]/table/tbody/tr[4]/td[2]/span/span'
                    xpath_from = '//*[@id="ix-3"]/div[2]/table/tbody/tr[2]/td[2]/div[1]/span[2]/a'
                    xpath_to = '//*[@id="ix-3"]/div[2]/table/tbody/tr[3]/td[2]/div[1]/span[2]/a'
                    xpath_gas = '/html/body/div[3]/div[3]/div[2]/div[2]/table/tbody/tr[8]/td[2]/span/span'
                    xpath_status = '/html/body/div[3]/div[3]/div[2]/div[2]/table/tbody/tr[2]/td[2]/h3/span'
                    xpath_height = '/html/body/div[3]/div[3]/div[2]/div[2]/table/tbody/tr[6]/td[2]/span/a'

                    _value = self.driver.find_element(By.XPATH, xpath_value).text
                    _from_address = self.driver.find_element(By.XPATH, xpath_from).text
                    _to_address = self.driver.find_element(By.XPATH, xpath_to).text
                    _gas = self.driver.find_element(By.XPATH, xpath_gas).text
                    _status = self.driver.find_element(By.XPATH, xpath_status).text
                    _height = self.driver.find_element(By.XPATH, xpath_height).text
                    _height = _height.replace(',', '')

                if _status == 'Success':
                    _status = True
                else:
                    _status = False

                yield TransferInfo(_value, _from_address, _to_address, _gas, _status, _height)

            except (NoSuchElementException, StaleElementReferenceException):
                INFO.logger.warning('链上交易处理中...')
                yield TransferInfo()

            self.driver.refresh()

    def nervos(self, is_token: bool = False) -> TransferInfo:
        while True:
            tx_id = str(self.url).split('/')[-1]
            try:
                # 可能出现页面自动刷新的情况，这边等他刷新完
                sleep(self.sleep_time)
                if is_token:
                    xpath_value = ''
                    xpath_from = ''
                    xpath_to = ''
                    xpath_gas = ''
                    xpath_status = ''
                    xpath_height = ''

                    _value = self.driver.find_element(By.XPATH, xpath_value).text
                    _from_address = self.driver.find_element(By.XPATH, xpath_from).text
                    # _to_address = self.driver.find_element(By.XPATH, xpath_to)
                    _to_address = ''
                    _gas = self.driver.find_element(By.XPATH, xpath_gas).text
                    _status = self.driver.find_element(By.XPATH, xpath_status).text
                    _height = self.driver.find_element(By.XPATH, xpath_height).text

                else:
                    xpath_gas = '//*[@id="root"]/div/div/div[2]/div/div[1]/div[2]/div[1]/div[1]/div[2]/div[2]/div/div'
                    xpath_status = '//*[@id="root"]/div/div/div[2]/div/div[1]/div[2]/div[1]/div[2]/div[2]/div[2]'
                    xpath_height = '//*[@id="root"]/div/div/div[2]/div/div[1]/div[2]/div[1]/div[1]/div[1]/div[2]/div/a'

                    _value = self.driver.find_element(By.CLASS_NAME, 'transactionOutputs')
                    _value = _value.find_elements(By.CLASS_NAME, 'transactionCellCapacity')
                    _value = _value[0].text.replace('\n', '').replace('CKB', '').replace(',', '')

                    _from_address = self.driver.find_element(By.CLASS_NAME, 'transactionInputs')
                    _from_address = _from_address.find_elements(By.CLASS_NAME, 'transactionCellAddressLink')[0]
                    _from_address = _from_address.get_attribute('href').split('/')[-1]

                    _to_address = self.driver.find_element(By.CLASS_NAME, 'transactionOutputs')
                    _to_address = _to_address.find_elements(By.CLASS_NAME, 'transactionCellAddressLink')[0]
                    _to_address = _to_address.get_attribute('href').split('/')[-1]

                    _gas = self.driver.find_element(By.XPATH, xpath_gas).text.replace('CKB', '').replace('\n', '')
                    _status = self.driver.find_element(By.XPATH, xpath_status)
                    _status = _status.text.replace('+', '').replace(' ', '').replace('Confirmations', '').replace('Confirmation', '')
                    if int(_status) > 24:
                        _status = 'Success'
                    else:
                        _status = 'Error'
                    _height = self.driver.find_element(By.XPATH, xpath_height).text
                    _height = _height.replace(',', '')

                if _status == 'Success':
                    _status = True
                else:
                    _status = False

                yield TransferInfo(_value, _from_address, _to_address, _gas, _status, _height)

            except (NoSuchElementException, StaleElementReferenceException):
                INFO.logger.warning('链上交易处理中...')
                yield TransferInfo()

            self.driver.refresh()

    def __del__(self):
        self.driver.quit()


if __name__ == '__main__':
    url = 'https://explorer.nervos.org/transaction/0x4f8a74bb04c2522d7456eaee0d41e1e4ee1f4b3eb37a9de7effc5304a4824ca8'
    # url = 'https://explorer.nervos.org/transaction/0x365f9311587cf6b544777f5340de573099de2d925f647a521e566aef9e22477a'
    c = BlockchainBrowser(url)
    f = c.nervos(is_token=False)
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
    c.__del__()
