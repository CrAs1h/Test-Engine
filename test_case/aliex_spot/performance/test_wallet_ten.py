# _*_ coding: utf-8 _*_
# Time:     2023/12/18 10:02
# Author:   Otter.Lin
# Describe:
from time import sleep

import allure
from decimal import DivisionByZero

from utils.database.mongo_control import MongoDB
from test_case.aliex_spot.account_utils import *
from model.superex_big_data import SuperexBigData
from utils.database.redshift import RedShift
from utils.context_function.time import TimeUtils


@allure.epic("现货")
@allure.feature("今日资产10分钟趋势 - 所有用户数据验证")
@allure.severity("normal")
class TestTodayTenMinAsset:
    r = RedShift()
    base_url = 'http://192.168.10.223:51102'
    mongo_db = MongoDB('superex', 'assets_statistics_ten_new')
    # 差值比
    difference_percent = 0.4

    def test_ten_assets(self):
        """
        生成10分钟资产数据
        :return:
        """
        request_time = TimeUtils().get_now_time()

        for x in range(1, 2):
            INFO.logger.error('请求时间：' + request_time)
            sleep_time = 0.1
            result = get(url=self.base_url + f'/v3/private/assets/init/swap/user/ten?time={request_time}').json()
            if result['msg'] != '':
                INFO.logger.error('请求时间：' + str(result))
            sleep(sleep_time)
            result = get(url=self.base_url + f'/v3/private/assets/init/swap/position/ten?time={request_time}').json()
            if result['msg'] != '':
                INFO.logger.error('请求时间：' + str(result))
            sleep(sleep_time)
            result = get(url=self.base_url + f'/v3/private/assets/init/spot/user/ten?time={request_time}').json()
            if result['msg'] != '':
                INFO.logger.error('请求时间：' + str(result))
            sleep(sleep_time)
            result = get(url=self.base_url + f'/v3/private/assets/init/scs/init/ten?time={request_time}').json()
            if result['msg'] != '':
                INFO.logger.error('请求时间：' + str(result))
            sleep(sleep_time)
            result = get(url=self.base_url + f'/v3/private/assets/init/otc/user/ten?time={request_time}').json()
            if result['msg'] != '':
                INFO.logger.error('请求时间：' + str(result))
            sleep(sleep_time)
            result = get(url=self.base_url + f'/v3/private/assets/init/finance/deposit/ten?time={request_time}').json()
            if result['msg'] != '':
                INFO.logger.error('请求时间：' + str(result))
            sleep(sleep_time)
            result = get(url=self.base_url + f'/v3/private/assets/init/finance/account/ten?time={request_time}').json()
            if result['msg'] != '':
                INFO.logger.error('请求时间：' + str(result))
            sleep(sleep_time)
            result = get(url=self.base_url + f'/v3/private/assets/init/activity/init/ten?time={request_time}').json()
            if result['msg'] != '':
                INFO.logger.error('请求时间：' + str(result))

    def test_verify_data_high(self):
        """
        数据波动比较
        :return:
        """
        hot_user = SuperexBigData.user_hotspot()
        INFO.logger.info(f"热点用户数量：{len(hot_user)}")
        for user in hot_user:
            user_id = user['user_id']
            # INFO.logger.info(f"Check: {user_id}")
            ten_data = self.mongo_db.find_and_sort({"userId": user_id}, ('window_start', -1))

            if len(ten_data) == 0:
                # 跳过是热点用户但是没资产的情况
                continue
            base_value = Decimal(str(ten_data[0]['usdtPrice']))
            if base_value <= 100:
                # 跳过基础值较小的情况，会受到行情波动有极大的影响
                continue
            for ten_data_item in ten_data:
                comparison_value = Decimal(str(ten_data_item['usdtPrice']))
                try:
                    temp = base_value / comparison_value
                except DivisionByZero:
                    INFO.logger.warning(f"{str(user_id)} : {ten_data_item['_id']} 资产为零，PASS")
                    continue

                if (1 + self.difference_percent < temp > 1) or temp < 1 - self.difference_percent:
                    INFO.logger.error(f"{str(user_id)} : {ten_data_item['ttlTime']} 与参考值有较大差距")

    # STEP 1
    def test_wallet_create(self):
        import time

        for x in range(1, 31):
            request_time = self.calculate_datetime(datetime.strptime(self.start_time, "%Y-%m-%d"), days=x)
            url = self.base_url + f'/v3/private/wallet/assets/everyday/profitAndLoss?time={request_time}'
            request_result = get(url=url).json()
            print(request_result)
            time.sleep(0.5)
        time.sleep(5)
        self.test_wallet_verify()

    # STEP 2
    def test_wallet_verify(self):
        hot_user = SuperexBigData.user_hotspot()
        INFO.logger.info(f"热点用户数量：{len(hot_user)}")

        for user_info in hot_user:
            user_id = user_info['user_id']
            wallet = self.r.query(f"select * from warehouse.assets_statistics_wallet_day "
                                  f"where user_id={user_id} and create_time_key>'{self.start_time}'")
            spot = self.r.query(f"select * from warehouse.assets_statistics_spot_day "
                                f"where user_id={user_id} and create_time_key>'{self.start_time}'")
            swap = self.r.query(f"select * from warehouse.assets_statistics_swap_day "
                                f"where user_id={user_id} and create_time_key>'{self.start_time}'")
            wallet_len = len(wallet)
            spot_len = len(spot)
            swap_len = len(swap)
            if spot_len == 30 or swap_len == 30:
                if wallet_len != 30:
                    INFO.logger.error(str(user_id))
