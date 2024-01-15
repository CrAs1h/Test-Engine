# _*_ coding: utf-8 _*_
# Time:     2023/12/8 14:03
# Author:   Otter.Lin
# Describe:
from decimal import DivisionByZero

import allure

from test_case.aliex_spot.account_utils import *
from utils.database.redshift import RedShift


@allure.epic("现货")
@allure.feature("钱包盈亏")
@allure.severity("normal")
class TestSpotAssetsTrendChart:
    r = RedShift()
    base_url = 'http://192.168.10.223:51102'
    # base_url = 'http://172.16.85.217:51102'
    user_id = 20221021
    # user_id = 20220113
    headers = {
        'userId': str(user_id),
        'language': 'zh-TC'
    }

    time = TimeUtils().get_current_datetime('D')
    # 充值划转用
    _time = TimeUtils().get_current_datetime('D') + ' 00:00:00'

    @allure.story("现货今日盈亏")
    def test_today_spot(self):
        result = get(
            url=self.base_url + f'/v3/user/spot/assets/trend/chart?type=1&page=1&pageSize=10',
            headers=self.headers
        ).json()
        end = get_current_spot_account(self.user_id)[0]

        result_start = self.r.query(f"select sum(usdt_price) as usdt_price from warehouse.assets_detail "
                                    f"where user_id={self.user_id} and create_time_key='{self.time}' "
                                    f"and operation in(1,7,8)")

        if result_start[0]['usdt_price'] is None:
            start = Decimal('0.0')
        else:
            start = result_start[0]['usdt_price']

        charge = get_charge_amount(self.user_id, self._time)
        withdraw = get_withdraw_amount(self.user_id, self._time)

        transfer_in = get_transfer_in_amount(self.user_id, self._time, 'spot')
        transfer_out = get_transfer_out_amount(self.user_id, self._time, 'spot')

        temp = end - start - charge + withdraw - transfer_in + transfer_out
        try:
            rate = temp / (start + charge + transfer_in)
        except DivisionByZero:
            rate = Decimal('0.0')
        INFO.logger.error(f"盈亏：{temp} >>> 盈亏率：{rate * Decimal('100.0')} >>> ")
        for item in result['data']:
            INFO.logger.error(f"盈亏：{item['profitAndLoss']} >>> "
                              f"盈亏率：{item['profitAndLossRatio']} >>> "
                              f"类型：{item['type']}")

    @allure.story("现货7日盈亏")
    def test_seven_spot(self):
        result = get(
            url=self.base_url + f'/v3/user/spot/assets/trend/chart?type=7&page=1&pageSize=10',
            headers=self.headers
        ).json()

        redshift_data = self.r.query(f"select * from warehouse.assets_statistics_spot_seven "
                                     f"where user_id={self.user_id} and create_time_key='{self.time}' limit 1")

        if len(redshift_data) > 0:
            profit = redshift_data[0]['profit_and_loss']
            ratio = redshift_data[0]['profit_and_loss_ratio']
        else:
            profit = Decimal('0.0')
            ratio = Decimal('0.0')
        INFO.logger.error(f"盈亏：{profit} >>> 盈亏率：{ratio} >>> ")

        for item in result['data']:
            INFO.logger.error(f"盈亏：{item['profitAndLoss']} >>> "
                              f"盈亏率：{item['profitAndLossRatio']} >>> "
                              f"类型：{item['type']}")

    @allure.story("现货30日盈亏")
    def test_spot_thirty(self):
        result = get(
            url=self.base_url + f'/v3/user/spot/assets/trend/chart?type=30&page=1&pageSize=10',
            headers=self.headers
        ).json()

        redshift_data = self.r.query(f"select * from warehouse.assets_statistics_spot_thirty "
                                     f"where user_id={self.user_id} and create_time_key='{self.time}' limit 1")

        if len(redshift_data) > 0:
            profit = redshift_data[0]['profit_and_loss']
            ratio = redshift_data[0]['profit_and_loss_ratio']
        else:
            profit = Decimal('0.0')
            ratio = Decimal('0.0')
        INFO.logger.error(f"盈亏：{profit} >>> 盈亏率：{ratio} >>> ")

        for item in result['data']:
            INFO.logger.error(f"盈亏：{item['profitAndLoss']} >>> "
                              f"盈亏率：{item['profitAndLossRatio']} >>> "
                              f"类型：{item['type']}")


if __name__ == '__main__':
    pass
