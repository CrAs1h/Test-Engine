# _*_ coding: utf-8 _*_
# Time:     2024/1/8 17:18
# Author:   Otter.Lin
# Describe:
from time import sleep
from decimal import Decimal

from selenium.webdriver.common.by import By
from selenium.common.exceptions import NoSuchElementException
from utils.selenium.driver import Driver
from utils.logging.log_decorator import INFO


class TransferInfo:
    def __init__(self, value: Decimal = Decimal('0'), from_address: str = '', to_address: str = '',
                 gas: Decimal = Decimal('0'), status: bool = False):
        self.value = value
        self.from_address = from_address
        self.to_address = to_address
        self.gas = gas
        self.status = status


class BlockchainBrowser:
    def __init__(self, _url):
        self.driver = Driver(_url).get_driver()

    def polygon(self) -> TransferInfo:
        while True:
            try:
                t = self.driver.find_element(By.XPATH, "//*[text()='新闻']")
                a = t.ul_element.find_element_by_xpath("./div")
                print(a.text)
                value = self.driver.find_element(By.XPATH, '//*[@id="wrapperContent"]/div/div/span[2]').text
                from_address = self.driver.find_element(By.XPATH,
                                                        '//*[@id="ContentPlaceHolder1_maintable"]/div[1]/div[7]/div[2]/div/span/a').text
                to_address = self.driver.find_element(By.XPATH,
                                                      '//*[@id="ContentPlaceHolder1_maintable"]/div[1]/div[8]/div[2]/div/span/a').text
                _gas = self.driver.find_element(By.XPATH, '//*[@id="ContentPlaceHolder1_spanTxFee"]/div/span[1]').text
                status = self.driver.find_element(By.XPATH,
                                                  '//*[@id="ContentPlaceHolder1_maintable"]/div[1]/div[2]/div[2]/span').text
                gas = Decimal(_gas.replace(' MATIC', ''))
                if status == 'Success':
                    status = True
                else:
                    status = False

                yield TransferInfo(value, from_address, to_address, gas, status)

            except NoSuchElementException:
                INFO.logger.warning('链上交易处理中...')
                yield TransferInfo()

            self.driver.refresh()

    def __del__(self):
        self.driver.quit()


if __name__ == '__main__':
    url = 'https://polygonscan.com/tx/0xbb044b0cb22dc92efa52df8c1c59f68f40a248cfa5dbfacc4a0f1eaaefeb9d07'
    a = BlockchainBrowser(url).polygon()
    while True:
        # 循环内做确认中的状态断言
        transactions = next(a)
        value = transactions.value
        gas = transactions.gas
        from_address = transactions.from_address
        to_address = transactions.to_address

        if transactions.status:
            break
        print(transactions.status)
        sleep(5)
