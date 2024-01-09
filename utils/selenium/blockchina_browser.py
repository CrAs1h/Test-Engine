# _*_ coding: utf-8 _*_
# Time:     2024/1/8 17:18
# Author:   Otter.Lin
# Describe:
from time import sleep
from decimal import Decimal

from selenium.webdriver.common.by import By

from utils.selenium.driver import Driver


class TransferInfo:
    def __init__(self, value: Decimal, from_address: str, to_address: str, gas: Decimal, status: bool):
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
            value = self.driver.find_element(By.XPATH, '//*[@id="wrapperContent"]/div/div/span[2]').text
            from_address = self.driver.find_element(By.XPATH,
                                                    '//*[@id="ContentPlaceHolder1_maintable"]/div[1]/div[7]/div[2]/div/span/a').text
            to_address = self.driver.find_element(By.XPATH,
                                                  '//*[@id="ContentPlaceHolder1_maintable"]/div[1]/div[8]/div[2]/div/span/a').text
            _gas = self.driver.find_element(By.XPATH, '//*[@id="ContentPlaceHolder1_spanTxFee"]/div/span[1]').text
            gas = Decimal(_gas.replace(' MATIC', ''))
            status = self.driver.find_element(By.XPATH,
                                              '//*[@id="ContentPlaceHolder1_maintable"]/div[1]/div[2]/div[2]/span').text
            if status == 'Success':
                status = True
            else:
                status = False
            yield TransferInfo(value, from_address, to_address, gas, status)
            self.driver.refresh()

    def __del__(self):
        self.driver.quit()


if __name__ == '__main__':
    url = 'https://polygonscan.com/tx/0xae3087740815e53e7a4ef78b929c462710530dc7a8254dab266d2c0836f4cec3'
    TransferInfo.__dict__
