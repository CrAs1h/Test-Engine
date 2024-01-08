# _*_ coding: utf-8 _*_
# Time:     2024/1/8 17:18
# Author:   Otter.Lin
# Describe:
from time import sleep
from decimal import Decimal

from selenium.webdriver.common.by import By

from utils.selenium.driver import Driver


class TransferInfo:
    def __init__(self, value: Decimal, from_address: str, to_address: str, gas: Decimal):
        self.value = value
        self.from_address = from_address
        self.to_address = to_address
        self.gas = gas


class BlockchainBrowser:
    @staticmethod
    def polygon(tx_id) -> TransferInfo:
        url = 'https://polygonscan.com/tx/' + tx_id
        return url
        driver = Driver(url).get_driver()
        value = driver.find_element(By.XPATH, '//*[@id="wrapperContent"]/div/div/span[2]').text
        from_address = driver.find_element(By.XPATH,
                                           '//*[@id="ContentPlaceHolder1_maintable"]/div[1]/div[7]/div[2]/div/span/a').text
        to_address = driver.find_element(By.XPATH,
                                         '//*[@id="ContentPlaceHolder1_maintable"]/div[1]/div[8]/div[2]/div/span/a').text
        _gas = driver.find_element(By.XPATH, '//*[@id="ContentPlaceHolder1_spanTxFee"]/div/span[1]').text
        gas = Decimal(_gas.replace(' MATIC', ''))
        driver.quit()
        return TransferInfo(value, from_address, to_address, gas)


if __name__ == '__main__':
    test = BlockchainBrowser.polygon('0xae3087740815e53e7a4ef78b929c462710530dc7a8254dab266d2c0836f4cec3')
    print(test.value)
