# _*_ coding: utf-8 _*_
# Time:     2023/11/30 17:02
# Author:   Otter.Lin
# Describe:
from decimal import Decimal
from time import sleep

import allure
from requests import get
from json import dumps

from utils.context_function.time import TimeUtils
from utils.database.mongo_control import MongoDB
from test_case.aliex_spot.account_utils import *


@allure.epic("现货")
@allure.feature("今日资产10分钟趋势")
@allure.severity("normal")
class TestTodayTenMinAsset:
    base_url = 'http://192.168.10.223:51102'
    mongo_db = MongoDB('superex', 'assets_statistics_ten')
    user_id = 20221021
    # user_id = 20220113

    def _request(self):
        # time = TimeUtils().get_current_datetime('s')
        time = '2023-12-18 17:10:00'
        INFO.logger.error('请求时间：' + time)
        sleep_time = 0
        result = get(url=self.base_url + f'/v3/private/assets/init/swap/user/ten?time={time}').json()
        INFO.logger.info(result)
        sleep(sleep_time)
        result = get(url=self.base_url + f'/v3/private/assets/init/swap/position/ten?time={time}').json()
        INFO.logger.info(result)
        sleep(sleep_time)
        result = get(url=self.base_url + f'/v3/private/assets/init/spot/user/ten?time={time}').json()
        INFO.logger.info(result)
        sleep(sleep_time)
        result = get(url=self.base_url + f'/v3/private/assets/init/scs/init/ten?time={time}').json()
        INFO.logger.info(result)
        sleep(sleep_time)
        result = get(url=self.base_url + f'/v3/private/assets/init/otc/user/ten?time={time}').json()
        INFO.logger.info(result)
        sleep(sleep_time)
        result = get(url=self.base_url + f'/v3/private/assets/init/finance/deposit/ten?time={time}').json()
        INFO.logger.info(result)
        sleep(sleep_time)
        result = get(url=self.base_url + f'/v3/private/assets/init/finance/account/ten?time={time}').json()
        INFO.logger.info(result)
        sleep(sleep_time)
        result = get(url=self.base_url + f'/v3/private/assets/init/activity/init/ten?time={time}').json()
        INFO.logger.info(result)

    @allure.story("断言数据准确性")
    def test_spot_backups(self):
        self._request()

        # 现货
        spot_usdt_amount, spot_btc_amount = get_spot_amount(self.user_id)
        # 合约
        swap_usdt_amount, swap_btc_amount = get_swap_amount(self.user_id)
        # 合约未实现盈亏
        swap_earnings_usdt_amount, swap_earnings_btc_amount = get_swap_position_amount(self.user_id)
        # P2P资产
        p2p_usdt_amount, p2p_btc_amount = get_p2p_amount(self.user_id)
        # 理财-利息资产
        finance_interest_usdt_amount, finance_interest_btc_amount = get_finance_amount(self.user_id)
        # 理财-持仓资产
        finance_deposit_usdt_amount, finance_deposit_btc_amount = get_finance_deposit_amount(self.user_id)
        # ET奖励资产 涵活动赠送的SCS
        et_rewards_usdt_amount, et_rewards_btc_amount = get_et_rewards_amount(self.user_id)
        # Scs奖励资产
        scs_usdt_amount, scs_btc_amount = get_scs_amount(self.user_id)

        usdt_total = (spot_usdt_amount + swap_usdt_amount + swap_earnings_usdt_amount + p2p_usdt_amount +
                      finance_deposit_usdt_amount + finance_interest_usdt_amount + et_rewards_usdt_amount +
                      scs_usdt_amount)
        btc_total = (spot_btc_amount + swap_btc_amount + swap_earnings_btc_amount + p2p_btc_amount +
                     finance_deposit_btc_amount + finance_interest_btc_amount + et_rewards_btc_amount + scs_btc_amount)

        INFO.logger.error(f"【USDT】{usdt_total}")
        INFO.logger.error(f"【btc】{btc_total}")

        # 获取当前时间段
        INFO.logger.warning(f"{TimeUtils().get_current_datetime('s')}")
        # 通过user_id 获取用户信息
        sleep(4)
        mongo_data = self.mongo_db.find_and_sort({"userId": self.user_id}, ('window_start', -1))
        if len(mongo_data):
            INFO.logger.error(f"以下为MongoDB查询结果  {mongo_data[0]['_id']}")
            INFO.logger.error(f"【USDT】   {mongo_data[0]['usdtPrice']}")
            INFO.logger.error(f"【btc】   {mongo_data[0]['btcAmount']}")
        else:
            INFO.logger.error('没有发现该用户的数据信息')

    @allure.story("断言接口")
    def test_spot_today_api(self):
        headers = {
            'userId': str(self.user_id),
            'language': 'zh-TC'
        }
        result = get(url='http://192.168.10.223:51102/v3/user/assets/trend/chart?type=1&page=1', headers=headers).json()
        for item in result['data']:
            time = TimeUtils().time_conversion(item['windowStart'])
            print(f"时间：{time}，  USDT金额：{item['usdtPrice']}，  BTC金额：{item['btcAmount']}")


if __name__ == '__main__':
    pass
