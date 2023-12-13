# _*_ coding: utf-8 _*_
# Time:     2023/11/30 17:02
# Author:   Otter.Lin
# Describe:
from time import sleep

import allure

from utils.context_function.time import TimeUtils
from test_case.aliex_spot.account_utils import *
from utils.database.redshift import RedShift


@allure.epic("现货")
@allure.feature("资产备份")
@allure.severity("normal")
class TestSnapShootSpotOverviewZeroAssets:
    r = RedShift()
    base_url = 'http://192.168.10.223:51102'
    user_id = 20221021
    sleep_time = 2
    today_time = TimeUtils().get_current_datetime('D')

    @allure.story('现货零点')
    def test_spot_day(self):
        """
        数据从 redshift detail 来
        :return:
        """
        INFO.logger.error('请求时间：' + self.today_time)
        request_result = get(
            url=self.base_url + f'/v3/private/spot/assets/everyday/snapshoot?time={self.today_time}').json()
        INFO.logger.info(request_result)
        sleep(self.sleep_time)

        usdt_total = self.r.query(
            f"select sum(usdt_price) as usdt_price from warehouse.assets_detail "
            f"where user_id={self.user_id} and create_time_key='{self.today_time}' and operation in(1,7,8)"
        )[0]
        INFO.logger.error(f"【USDT】{usdt_total['usdt_price']}")

        result = self.r.query(f"select * from warehouse.snapshoot_spot_overview_zero_assets "
                              f"where user_id={self.user_id} and create_time_key='{self.today_time}'")
        if len(result) == 0:
            INFO.logger.error('null')
        else:
            INFO.logger.error(f"【USDT】{result[0]['usdt_price']}")

        # 断言
        assert usdt_total['usdt_price'] == result[0]['usdt_price']


if __name__ == '__main__':
    pass
