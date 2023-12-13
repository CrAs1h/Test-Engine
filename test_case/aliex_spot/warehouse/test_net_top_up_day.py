# _*_ coding: utf-8 _*_
# Time:     2023/12/6 16:13
# Author:   Otter.Lin
# Describe:
import allure

from utils.logging.log_decorator import INFO
from utils.context_function.time import TimeUtils
from test_case.aliex_spot.account_utils import *
from utils.database.redshift import RedShift
from utils.context_function.calculate import _round


@allure.epic("现货")
@allure.feature("资产备份")
@allure.severity("normal")
class TestNetTopUpDay:
    r = RedShift()
    base_url = 'http://192.168.10.223:51102'
    user_id = 20221021

    @allure.story('净充值')
    def test_net_top_up_day(self):
        current_time = TimeUtils.get_current_datetime('D')
        yesterday_time = TimeUtils.calculate_later_datetime(days=-1)[:11]
        result = get(url=self.base_url + f'/v3/private/netTopUp/everyday/save?time={current_time}').json()
        INFO.logger.info(result)
        # 获取数据库数据
        in_amount = get_charge_amount(self.user_id, is_yesterday=True)
        out_amount = get_withdraw_amount(self.user_id, is_yesterday=True)

        in_out = in_amount - out_amount
        INFO.logger.error(f"差值：{in_out}")
        INFO.logger.error(f"入金：{in_amount}")
        INFO.logger.error(f"出金：{out_amount}")

        # 断言数据
        result = self.r.query(f"select * from warehouse.net_top_up_day where user_id={self.user_id} "
                              f"and create_time_key='{yesterday_time}'")
        if len(result) == 0:
            raise ValueError('没有发现断言数据')
        INFO.logger.error(f"【usdt_price】{result[0]['usdt_price']}")
        INFO.logger.error(f"入金：{result[0]['in_price']}")
        INFO.logger.error(f"出金：{result[0]['out_price']}")

        # 保留 10 位小数
        assert _round(in_out, 10, 1) == result[0]['usdt_price']
        assert _round(in_amount, 10, 1) == result[0]['in_price']
        assert _round(out_amount, 10, 1) == result[0]['out_price']


if __name__ == '__main__':
    pass
