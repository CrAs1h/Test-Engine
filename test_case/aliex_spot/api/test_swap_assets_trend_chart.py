# _*_ coding: utf-8 _*_
# Time:     2023/12/8 14:03
# Author:   Otter.Lin
# Describe:
from decimal import DivisionByZero, InvalidOperation

import allure

from utils.context_function.time import TimeUtils
from test_case.aliex_spot.account_utils import *
from utils.database.redshift import RedShift
from utils.context_function.calculate import round_


@allure.epic("现货")
@allure.feature("钱包盈亏")
@allure.severity("normal")
class TestSwapAssetsTrendChart:
    r = RedShift()
    base_url = 'http://192.168.10.223:51102'
    user_id = 20221021
    headers = {
        'userId': str(user_id),
        'language': 'zh-TC'
    }

    time = TimeUtils().get_current_datetime('D')
    # 充值划转用
    _time = TimeUtils().get_current_datetime('D') + ' 00:00:00'

    @allure.story("合约今日盈亏")
    def test_swap_today(self):
        result = get(url=self.base_url + f'/v3/user/swap/assets/trend/chart?type=1&page=1&pageSize=10',
                     headers=self.headers).json()
        end = get_swap_amount(self.user_id)[0]

        result_start = self.r.query(f"select sum(usdt_price) as usdt_price from warehouse.assets_detail "
                                    f"where user_id={self.user_id} and create_time_key='{self.time}' "
                                    f"and operation in(2)")
        position = get_swap_position_amount(self.user_id)[0]
        if result_start[0]['usdt_price'] is None:
            start = Decimal('0.0')
        else:
            start = result_start[0]['usdt_price']

        charge = get_transfer_in_amount(self.user_id, self._time, 'swap')
        withdraw = get_transfer_out_amount(self.user_id, self._time, 'swap')

        temp = end - start - charge + withdraw + position
        try:
            rate = temp / (start + charge)
        except (DivisionByZero, InvalidOperation):
            rate = Decimal('0.0')
        INFO.logger.error(f"盈亏：{temp} >>> 盈亏率：{rate} >>> ")
        for item in result['data']:
            INFO.logger.error(f"盈亏：{item['profitAndLoss']} >>> "
                              f"盈亏率：{item['profitAndLossRatio']} >>> "
                              f"类型：{item['type']}")

    @allure.story("现货7日盈亏")
    def test_seven_swap(self):
        result = get(
            url=self.base_url + f'/v3/user/swap/assets/trend/chart?type=7&page=1&pageSize=10',
            headers=self.headers
        ).json()

        redshift_data = self.r.query(f"select * from warehouse.assets_statistics_swap_seven "
                                     f"where user_id={self.user_id} and create_time_key='{self.time}' limit 1")

        if len(redshift_data) > 0:
            profit = Decimal(str(round_(redshift_data[0]['profit_and_loss'], 13)))
            ratio = Decimal(str(round_(redshift_data[0]['profit_and_loss_ratio'], 13)))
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

    @allure.story("现货30日盈亏")
    def test_swap_thirty(self):
        result = get(
            url=self.base_url + f'/v3/user/swap/assets/trend/chart?type=30&page=1&pageSize=10',
            headers=self.headers
        ).json()

        redshift_data = self.r.query(f"select * from warehouse.assets_statistics_swap_thirty "
                                     f"where user_id={self.user_id} and create_time_key='{self.time}' limit 1")

        if len(redshift_data) > 0:
            profit = Decimal(str(round_(redshift_data[0]['profit_and_loss'], 13,2)))
            ratio = Decimal(str(round_(redshift_data[0]['profit_and_loss_ratio'], 13,2)))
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
