# _*_ coding: utf-8 _*_
# Time:     2024/1/16 09:32
# Author:   Otter.Lin
# Describe:
import allure

from utils.database.impala import Impala
from test_case.aliex_spot.account_utils import *
from utils.context_function.time import TimeUtils
from utils.database.mongo_control import MongoDB


@allure.epic("现货")
@allure.feature("资产备份")
@allure.severity("normal")
class TestUserAssetsStatisticDay:
    hot_user = Impala('ods').query("select user_id from ods_superex_big_data_user_hotspot")
    today_utc = TimeUtils().calculate_time(
        TimeUtils().calculate_time(time_format='D', time_type='datetime'),
        time_type='datetime',
        hours=-8
    )

    def setup_class(self):
        """
        处理数据
        :return:
        """
        INFO.logger.error('请求时间：' + str(self.today_utc))
        TestUserAssetsStatisticDay.hot_user = [x['user_id'] for x in self.hot_user]

    @allure.story('现货每日资产备份')
    def test_spot_day(self):
        mg_detail = MongoDB('superex', 'user_assets_detail')
        detail_result = mg_detail.find({"create_time": self.today_utc, "type": {"$in": [1, 7, 8]}})
        self.assert_data(detail_result, _type='spot')

    @allure.story('合约每日资产备份')
    def test_swap_day(self):
        mg_detail = MongoDB('superex', 'user_assets_detail')
        detail_result = mg_detail.find({"create_time": self.today_utc, "type": {"$in": [2]}})
        position_result = mg_detail.find({"create_time": self.today_utc, "type": {"$in": [3]}})
        self.assert_data(detail_result, position_result, 'swap')

    @allure.story('钱包每日资产备份')
    def test_wallet_day(self):
        mg_detail = MongoDB('superex', 'user_assets_detail')
        detail_result = mg_detail.find({"create_time": self.today_utc, "type": {"$in": [1, 2, 4, 5, 6, 7, 8]}})
        position_result = mg_detail.find({"create_time": self.today_utc, "type": {"$in": [3]}})
        self.assert_data(detail_result, position_result, 'wallet')

    def assert_data(self, detail_result, position_result: list = None, _type: str = 'spot'):
        detail_list = dict()
        position_list = dict()
        # 根据 USERID 聚合求和
        for item in detail_result:
            if not detail_list.__contains__(item['user_id']):
                detail_list[item['user_id']] = Decimal('0')
            detail_list[item['user_id']] = detail_list[item['user_id']] + Decimal(item['amount_usdt'])

        if position_result:
            for item in position_result:
                if not position_list.__contains__(item['user_id']):
                    position_list[item['user_id']] = Decimal('0')
                position_list[item['user_id']] = position_list[item['user_id']] + Decimal(item['amount_usdt'])

        #  根据类型选择数据源
        if _type == 'spot':
            mg_day = MongoDB('superex', 'user_assets_statistics_spot_day')
        elif _type == 'swap':
            mg_day = MongoDB('superex', 'user_assets_statistics_swap_day')
        elif _type == 'wallet':
            mg_day = MongoDB('superex', 'user_assets_statistics_wallet_day')
        else:
            raise ValueError('_type error')

        # 资产断言
        for user_id, usdt in detail_list.items():
            # 如果不是热点用户则跳过
            if user_id in self.hot_user:
                # 校验数据
                day = mg_day.find_one({"create_time": self.today_utc, "user_id": user_id})
                assert Decimal(day['total_usdt']) == usdt

        # 盈亏断言
        if position_result:
            for user_id, usdt in position_list.items():
                # 如果不是热点用户则跳过
                if user_id in self.hot_user:
                    # 校验数据
                    day = mg_day.find_one({"create_time": self.today_utc, "user_id": user_id})
                    assert Decimal(day['position_usdt']) == usdt


if __name__ == '__main__':
    pass
