# _*_ coding: utf-8 _*_
# Time:     2023/12/11 17:37
# Author:   Otter.Lin
# Describe:
# _*_ coding: utf-8 _*_
# Time:     2023/11/30 17:02
# Author:   Otter.Lin
# Describe:
import random

import allure

from test_case.aliex_spot.account_utils import *
from utils.database.redshift import RedShift


@allure.epic("现货")
@allure.feature("测试数据生成")
@allure.severity("normal")
class TestInitTest:
    r = RedShift()
    user_id = 20221021
    today_time = TimeUtils().get_current_datetime('D')

    end_time = TimeUtils.calculate_later_datetime(days=-1)[:10]
    start_time = TimeUtils.calculate_later_datetime(days=-7)[:10]
    INFO.logger.error(f"时间范围：{start_time} - {end_time}")

    def test_add_spot_zero_data(self):
        # 现货 - 零点
        day_limit = 35
        for i in range(-1, -1 * day_limit - 1, -1):
            time = TimeUtils.calculate_later_datetime(days=i)[:10]
            amount = random.uniform(0, 2000)
            sql = (f"INSERT INTO warehouse.snapshoot_spot_overview_zero_assets  "
                   f"VALUES ('{self.user_id}_{time}', {self.user_id}, '{amount}', '{self.today_time}', '{time}')")
            print(sql)
            self.r.execute(sql)

    def test_add_spot_day_data(self):
        # 现货 - 每日
        day_limit = 35
        for i in range(-1, -1 * day_limit - 1, -1):
            time = TimeUtils.calculate_later_datetime(days=i)[:10]
            amount = random.uniform(0, 2000)
            sql = (f"INSERT INTO warehouse.assets_statistics_spot_day  "
                   f"VALUES ('{self.user_id}_{time}', {self.user_id},"
                   f" '{amount}','2023-12-26 00:00:00', '{self.today_time}', '{time}')")
            print(sql)
            self.r.execute(sql)

    def test_add_swap_zero_data(self):
        # 合约 - 零点
        day_limit = 35
        for i in range(-1, -1 * day_limit - 1, -1):
            time = TimeUtils.calculate_later_datetime(days=i)[:10]
            amount = random.uniform(0, 2000)
            sql = (f"INSERT INTO warehouse.snapshoot_swap_overview_zero_assets  "
                   f"VALUES ('{self.user_id}_{time}', {self.user_id}, '{amount}', '{self.today_time}', '{time}')")
            print(sql)
            self.r.execute(sql)

    def test_add_swap_day_data(self):
        # 合约 - 每日
        day_limit = 35
        for i in range(-1, -1 * day_limit - 1, -1):
            time = TimeUtils.calculate_later_datetime(days=i)[:10]
            amount = random.uniform(0, 2000)
            position = Decimal(str(random.randint(0, 5)))
            sql = (f"INSERT INTO warehouse.assets_statistics_swap_day  "
                   f"VALUES ('{self.user_id}_{time}', {self.user_id},"
                   f" '{amount}','{position}','2023-12-26 00:00:00', '{self.today_time}', '{time}')")
            print(sql)
            self.r.execute(sql)

    def test_add_wallet_zero_data(self):
        # 钱包 - 零点
        day_limit = 50
        for i in range(-1, -1 * day_limit - 1, -1):
            time = TimeUtils.calculate_later_datetime(days=i)[:10]
            amount = random.uniform(0, 2000)
            sql = (f"INSERT INTO warehouse.snapshoot_wallet_overview_zero_assets  "
                   f"VALUES ('{self.user_id}_{time}', {self.user_id}, '{amount}', '{self.today_time}', '{time}')")
            print(sql)
            self.r.execute(sql)

    def test_add_wallet_day_data(self):
        # 钱包 - 每日
        day_limit = 35
        for i in range(-1, -1 * day_limit - 1, -1):
            time = TimeUtils.calculate_later_datetime(days=i)[:10]
            amount = random.uniform(0, 2000)
            position = random.randint(-2, 2)
            sql = (f"INSERT INTO warehouse.assets_statistics_wallet_day  "
                   f"VALUES ('{self.user_id}_{time}', {self.user_id}, '{amount}', '{position}'"
                   f",'2023-12-26 00:00:00','2023-12-26 00:00:00', '{time}')")
            print(sql)
            self.r.execute(sql)

    def test_add_charge_data(self):
        # 充值
        day_limit = 40
        for i in range(-1, -1 * day_limit - 1, -1):
            if random.randint(0, 2) == 1:
                continue
            _data = [0, 23.123123, 3054.2123, 100, 59.1211313, 1.009]
            in_data = random.choice(_data)
            out_data = random.choice(_data)
            # 净充值
            usdt = Decimal(str(in_data)) - Decimal(str(out_data))
            time = TimeUtils.calculate_later_datetime(days=i)[:10]
            sql = (f"INSERT INTO warehouse.net_top_up_day "
                   f"VALUES ('{time}_{self.user_id}', {self.user_id}, '{str(usdt)}', '{in_data}', '{out_data}',"
                   f" '{self.today_time}', '{self.today_time}', '{time}')")
            print(sql)
            self.r.execute(sql)

    def test_add_transfer_spot_data(self):
        # 现货 - 划转
        day_limit = 40
        for i in range(-1, -1 * day_limit - 1, -1):
            if random.randint(0, 3) == 1:
                continue
            _data = [0, 23.123123, 3054.2123, 100, 59.1211313, 1.009]
            in_data = random.choice(_data)
            out_data = random.choice(_data)
            # 净充值
            usdt = Decimal(str(in_data)) - Decimal(str(out_data))
            time = TimeUtils.calculate_later_datetime(days=i)[:10]
            sql = (f"INSERT INTO warehouse.spot_net_transfer_in_day "
                   f"VALUES ('{time}_{self.user_id}', {self.user_id}, '{str(usdt)}', '{in_data}', '{out_data}',"
                   f" '{self.today_time}', '{self.today_time}', '{time}')")
            print(sql)
            self.r.execute(sql)

    def test_add_transfer_swap_data(self):
        # 合约 - 划转
        day_limit = 20
        for i in range(-1, -1 * day_limit - 1, -1):
            if random.randint(0, 2) == 1:
                continue
            _data = [0, 23.123123, 3054.2123, 100, 59.1211313, 1.009]
            in_data = random.choice(_data)
            out_data = random.choice(_data)
            # 净充值
            usdt = Decimal(str(in_data)) - Decimal(str(out_data))
            time = TimeUtils.calculate_later_datetime(days=i)[:10]
            sql = (f"INSERT INTO warehouse.swap_net_transfer_in_day "
                   f"VALUES ('{time}_{self.user_id}', {self.user_id}, '{str(usdt)}', '{in_data}', '{out_data}',"
                   f" '{self.today_time}', '{self.today_time}', '{time}')")
            print(sql)
            self.r.execute(sql)


if __name__ == '__main__':
    pass
