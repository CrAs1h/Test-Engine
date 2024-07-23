# _*_ coding: utf-8 _*_
# Time:     2023/11/30 17:02
# Author:   Otter.Lin
# Describe:
import allure
from demjson import encode
from requests import get

from test_case.aliex_spot.account_utils import *
from utils.context_function.calculate import round_
from utils.context_function.time import *


@allure.epic("现货")
@allure.feature("7天30天资产趋势")
@allure.severity("normal")
class TestTodayTenMinAsset:
    base_url = 'http://192.168.66.166:31445'
    mongo_db = MongoDB('superex', 'assets_statistics_day_new')
    user_id = 20221002

    @allure.story("断言数据准确性")
    def test_backups(self):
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
        # 自由区资产
        free_usdt, free_btc = get_free_spot_amount(self.user_id)
        usdt_total = (spot_usdt_amount + swap_usdt_amount + swap_earnings_usdt_amount + p2p_usdt_amount +
                      finance_deposit_usdt_amount + finance_interest_usdt_amount + et_rewards_usdt_amount +
                      scs_usdt_amount + free_usdt)
        btc_total = (spot_btc_amount + swap_btc_amount + swap_earnings_btc_amount + p2p_btc_amount +
                     finance_deposit_btc_amount + finance_interest_btc_amount + et_rewards_btc_amount + scs_btc_amount + free_btc)

        INFO.logger.error(f"【USDT】{round_(usdt_total, 6, 2)}")
        INFO.logger.error(f"【btc】{round_(btc_total, 6, 2)}")

        # 获取当前时间段
        INFO.logger.warning(f"{TimeUtils().get_now_time()}")
        # 通过user_id 获取用户信息
        mongo_data = self.mongo_db.find_and_sort({"user_id": self.user_id}, ('create_time', -1))
        if len(mongo_data):
            INFO.logger.error(f"以下为MongoDB查询结果  {mongo_data[0]['_id']}")
            INFO.logger.error(f"【USDT】   {mongo_data[0]['total_usdt']}")
            INFO.logger.error(f"【btc】   {mongo_data[0]['total_btc']}")
        else:
            INFO.logger.error('没有发现该用户的数据信息')

    @allure.story("断言接口")
    def test_spot_today_api(self):
        headers = {
            'userId': str(self.user_id),
            'language': 'zh-TC'
        }
        result = get(url=self.base_url + '/v3/user/assets/trend/chart/new?type=7&page=1', headers=headers).json()
        INFO.logger.warning('七日数据：' + encode(result))
        INFO.logger.warning(f"记录条数：【{len(result['data'])}】")
        for item in result['data']:
            _time = TimeUtils.time_conversion(item['windowStart'])
            INFO.logger.info(f"时间：{_time}，  USDT金额：{item['usdtPrice']}，  BTC金额：{item['btcAmount']}")

        result = get(url=self.base_url + '/v3/user/assets/trend/chart/new?type=30&page=1', headers=headers).json()
        INFO.logger.warning('三十日数据：' + encode(result))
        INFO.logger.warning(f"记录条数：【{len(result['data'])}】")
        for item in result['data']:
            _time = TimeUtils.time_conversion(item['windowStart'])
            INFO.logger.info(f"时间：{_time}，  USDT金额：{item['usdtPrice']}，  BTC金额：{item['btcAmount']}")


if __name__ == '__main__':
    pass
