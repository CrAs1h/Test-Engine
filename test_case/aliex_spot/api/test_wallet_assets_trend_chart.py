# _*_ coding: utf-8 _*_
# Time:     2023/12/8 14:03
# Author:   Otter.Lin
# Describe:
from decimal import DivisionByZero

import allure

from utils.context_function.time import TimeUtils
from test_case.aliex_spot.account_utils import *
from utils.database.redshift import RedShift
from utils.context_function.calculate import round_


@allure.epic("现货")
@allure.feature("钱包盈亏")
@allure.severity("normal")
class TestWalletAssetsTrendChart:
    r = RedShift()
    base_url = 'http://192.168.10.223:51102'
    user_id = 20221021
    headers = {
        'userId': str(user_id),
        'language': 'zh-TC'
    }

    time = TimeUtils().get_current_datetime('D')

    @allure.story("钱包今日盈亏")
    def test_wallet(self):
        result = get(url=self.base_url + f'/v3/user/wallet/assets/trend/chart?type=1&page=1&pageSize=10',
                     headers=self.headers).json()
        # 这里包含的今日盈亏
        end = get_wallet_account(self.user_id)

        result_start = self.r.query(f"select sum(usdt_price) as usdt_price from warehouse.assets_detail "
                                    f"where user_id={self.user_id} and create_time_key='{self.time}' "
                                    f"and operation in(1,2,4,5,6,7,8)")
        if result_start[0]['usdt_price'] is None:
            start = Decimal('0.0')
        else:
            start = result_start[0]['usdt_price']

        charge = get_charge_amount(self.user_id, self.time)
        withdraw = get_withdraw_amount(self.user_id, self.time)

        temp = end - start - charge + withdraw
        try:
            rate = temp / (start + charge)
        except DivisionByZero:
            rate = Decimal('0.0')
        INFO.logger.error(f"盈亏：{temp} >>> 盈亏率：{rate} >>> ")
        for item in result['data']:
            INFO.logger.error(f"盈亏：{item['profitAndLoss']} >>> "
                              f"盈亏率：{item['profitAndLossRatio']} >>> "
                              f"类型：{item['type']}")

    @allure.story("钱包7日盈亏")
    def test_seven_wallet(self):
        result = get(
            url=self.base_url + f'/v3/user/wallet/assets/trend/chart?type=7&page=1&pageSize=10',
            headers=self.headers
        ).json()

        redshift_data = self.r.query(f"select * from warehouse.assets_statistics_wallet_seven "
                                     f"where user_id={self.user_id} and create_time_key='{self.time}' limit 1")

        if len(redshift_data) > 0:
            profit = round_(redshift_data[0]['profit_and_loss'], 12)
            ratio = round_(redshift_data[0]['profit_and_loss_ratio'], 12)
        else:
            profit = Decimal('0.0')
            ratio = Decimal('0.0')
        INFO.logger.error(f"盈亏：{profit} >>> 盈亏率：{ratio} >>> ")

        for item in result['data']:
            INFO.logger.error(f"盈亏：{item['profitAndLoss']} >>> "
                              f"盈亏率：{item['profitAndLossRatio']} >>> "
                              f"类型：{item['type']}")

        assert profit == Decimal(str(result['data'][0]['profitAndLoss']))
        assert ratio == Decimal(str(result['data'][0]['profitAndLossRatio']))

    @allure.story("钱包30日盈亏")
    def test_swap_thirty(self):
        result = get(
            url=self.base_url + f'/v3/user/wallet/assets/trend/chart?type=30&page=1&pageSize=10',
            headers=self.headers
        ).json()

        redshift_data = self.r.query(f"select * from warehouse.assets_statistics_wallet_thirty "
                                     f"where user_id={self.user_id} and create_time_key='{self.time}' limit 1")

        if len(redshift_data) > 0:
            profit = round_(redshift_data[0]['profit_and_loss'], 12)
            ratio = round_(redshift_data[0]['profit_and_loss_ratio'], 12)
        else:
            profit = Decimal('0.0')
            ratio = Decimal('0.0')
        INFO.logger.error(f"盈亏：{profit} >>> 盈亏率：{ratio} >>> ")

        for item in result['data']:
            INFO.logger.error(f"盈亏：{item['profitAndLoss']} >>> "
                              f"盈亏率：{item['profitAndLossRatio']} >>> "
                              f"类型：{item['type']}")
        assert profit == Decimal(str(result['data'][0]['profitAndLoss']))
        assert ratio == Decimal(str(result['data'][0]['profitAndLossRatio']))


if __name__ == '__main__':
    pass
