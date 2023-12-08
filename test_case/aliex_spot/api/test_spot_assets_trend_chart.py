# _*_ coding: utf-8 _*_
# Time:     2023/12/8 14:03
# Author:   Otter.Lin
# Describe:
from decimal import DivisionByZero

import allure

from utils.context_function.time import TimeUtils
from test_case.aliex_spot.account_utils import *
from utils.database.redshift import RedShift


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
    def test_swap(self):
        result = get(url=self.base_url + f'/v3/user/spot/assets/trend/chart?type=1&page=1&pageSize=10',
                     headers=self.headers).json()
        end = get_current_spot_account(self.user_id)[0]
        # result_start = self.r.query(f"select * from warehouse.snapshoot_wallet_overview_zero_assets "
        #                             f"where user_id={self.user_id} and create_time_key='{self.time}'")
        result_start = self.r.query(f"select sum(usdt_price) as usdt_price from warehouse.assets_detail "
                                    f"where user_id={self.user_id} and create_time_key='{self.time}' "
                                    f"and operation in(1,7,8)")
        if len(result_start) == 0:
            start = Decimal('0.0')
        else:
            start = result_start[0]['usdt_price']

        charge = get_charge_amount(self.user_id, self.time)
        withdraw = get_withdraw_amount(self.user_id, self.time)

        transfer_in = get_transfer_in_amount(self.user_id, 'spot')
        transfer_out = get_transfer_out_amount(self.user_id, 'swap')

        temp = end - start - charge + withdraw - transfer_in + transfer_out
        try:
            rate = temp / (start + charge)
        except DivisionByZero:
            rate = Decimal('0.0')
        INFO.logger.error(f"盈亏：{temp} >>> 盈亏率：{rate} >>> ")
        for item in result['data']:
            time = TimeUtils().time_conversion(item['windowStart'])
            INFO.logger.error(f"盈亏：{item['profitAndLoss']} >>> "
                              f"盈亏率：{item['profitAndLossRatio']} >>> "
                              f"类型：{item['type']}")
