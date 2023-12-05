# _*_ coding: utf-8 _*_
# Time:     2023/11/30 17:02
# Author:   Otter.Lin
# Describe:
import allure

from test_case.aliex_spot.account_utils import *
from utils.context_function.time import TimeUtils
from utils.database.redshift import RedShift


# todo 未完成

@allure.epic("现货")
@allure.feature("资产备份")
@allure.severity("normal")
class TestAssetsStatisticThirtySpotDay:
    r = RedShift()

    @allure.story('现货30日')
    def test_spot_thirty_day(self):
        user_id = 20221043
        # 现货
        spot_usdt_amount, spot_btc_amount = get_spot_amount(user_id)
        # ET奖励资产 涵活动赠送的SCS
        et_rewards_usdt_amount, et_rewards_btc_amount = get_et_rewards_amount(user_id)
        # Scs奖励资产
        scs_usdt_amount, scs_btc_amount = get_scs_amount(user_id)

        usdt_total = (spot_usdt_amount + et_rewards_usdt_amount + scs_usdt_amount)

        INFO.logger.error(f"【USDT】{usdt_total}")
        current_time = TimeUtils().get_current_datetime('D')

        result = self.r.query(f"select * from warehouse.assets_statistics_spot_day "
                              f"where user_id={user_id} and create_time_key='{current_time}'")
        INFO.logger.error(f"【USDT】{result[0]['usdt_price']}")
        assert usdt_total == result[0]['usdt_price']

        result = self.r.query(f"select * from warehouse.assets_statistics_spot_thirty "
                              f"where user_id={user_id} and create_time_key='{current_time}'")
        INFO.logger.error(f"【USDT】{result[0]['usdt_price']}")
        assert usdt_total == result[0]['usdt_price']


if __name__ == '__main__':
    pass
