# _*_ coding: utf-8 _*_
# Time:     2023/11/30 17:02
# Author:   Otter.Lin
# Describe:
from decimal import Decimal
from time import sleep

import allure

from utils.logging.log_decorator import INFO
from utils.context_function.time import TimeUtils
from utils.database.mongo_control import MongoDB
from test_case.aliex_spot.account_utils import *
from utils.database.redshift import RedShift


@allure.epic("现货")
@allure.feature("资产备份")
@allure.severity("normal")
class TestAssetsStatisticsSpotDay:
    r = RedShift()
    base_url = 'http://192.168.10.223:51102'
    user_id = 20221021
    sleep_time = 2
    time = TimeUtils().get_current_datetime('D')

    @allure.story('现货每日')
    def test_spot_day(self):
        INFO.logger.error('请求时间：' + self.time)
        request_result = get(url=self.base_url + f'/v3/private/spot/assets/everyday/snapshoot?time={self.time}').json()
        INFO.logger.info(request_result)
        sleep(self.sleep_time)
        # 现货
        spot_usdt_amount, spot_btc_amount = get_spot_amount(self.user_id)
        # ET奖励资产 涵活动赠送的SCS
        et_rewards_usdt_amount, et_rewards_btc_amount = get_et_rewards_amount(self.user_id)
        # Scs奖励资产
        scs_usdt_amount, scs_btc_amount = get_scs_amount(self.user_id)

        usdt_total = (spot_usdt_amount + et_rewards_usdt_amount + scs_usdt_amount)

        INFO.logger.error(f"【USDT】{usdt_total}")
        current_time = TimeUtils().get_current_datetime('D')

        result = self.r.query(f"select * from warehouse.assets_statistics_spot_day "
                              f"where user_id={self.user_id} and create_time_key='{current_time}'")
        if len(result)==0:
            INFO.logger.error('null')
        else:
            INFO.logger.error(f"【USDT】{result[0]['usdt_price']}")



if __name__ == '__main__':
    pass
