# _*_ coding: utf-8 _*_
# Time:     2023/12/1 17:57
# Author:   Otter.Lin
# Describe:
from decimal import Decimal, DivisionByZero
from datetime import datetime

import allure
import pytest

from utils.database.mongo_control import MongoDB
from test_case.aliex_spot.account_utils import *
from utils.context_function.time import TimeUtils


@allure.epic("现货")
@allure.feature("盈亏分析")
@allure.severity("critical")
class TestSpotDaysIncome:
    # TODO 更换集合名称
    mongo_db = MongoDB('superex', 'assets_statistics_day')
    user_id = 20221021
    # 今日
    today_earnings = Decimal('0.0')
    today_time = TimeUtils.get_current_datetime('D') + ' 00:00:00'
    today_time_dt = datetime.strptime(today_time, '%Y-%m-%d %H:%M:%S')
    # 七日时间
    seven_earnings = Decimal('0.0')
    seven_time = TimeUtils.calculate_later_datetime(days=-7)[:11] + '00:00:00'
    # 30日时间
    thirty_earnings = Decimal('0.0')
    thirty_time = TimeUtils.calculate_later_datetime(days=-30)[:11] + '00:00:00'

    @pytest.mark.skip
    @allure.story("今日盈亏")
    def test_spot_today_earnings(self):
        # 期末
        end_usdt_amount = get_current_spot_account(self.user_id)[0]
        # todo 期初
        try:
            start_usdt_amount = self.mongo_db.find({"userId": self.user_id, "window_start": self.today_time_dt})
            if len(start_usdt_amount) > 0:
                start_usdt_amount = Decimal(str(start_usdt_amount[0]['usdtPrice']))
            else:
                start_usdt_amount = Decimal('0.0')
        except KeyError:
            start_usdt_amount = Decimal('0.0')
            INFO.logger.error('没有初期数据，请核实')
        # 充值
        charge_amount = get_charge_amount(self.user_id, create_time=self.today_time)
        # 提现
        withdraw_amount = get_withdraw_amount(self.user_id, create_time=self.today_time)
        # 转入
        transfer_in = get_transfer_in_amount(self.user_id, create_time=self.today_time, transfer_type='spot')
        # 转出
        transfer_out = get_transfer_out_amount(self.user_id, create_time=self.today_time, transfer_type='spot')
        # 计算盈亏
        TestSpotDaysIncome.today_earnings = end_usdt_amount - start_usdt_amount - (charge_amount - withdraw_amount) - (
                transfer_in - transfer_out)

        INFO.logger.error(f'今日盈亏：{self.today_earnings}')

    @pytest.mark.skip
    @allure.story("今日盈亏率")
    def test_spot_today_earnings_ratio(self):
        # todo 期初
        try:
            start_usdt_amount = self.mongo_db.find({"userId": self.user_id, "window_start": self.today_time_dt})
            if len(start_usdt_amount) > 0:
                start_usdt_amount = Decimal(str(start_usdt_amount[0]['usdtPrice']))
            else:
                start_usdt_amount = Decimal('0.0')
        except KeyError:
            start_usdt_amount = Decimal('0.0')
            INFO.logger.error('没有初期数据，请核实')
        # 充值
        charge_amount = get_charge_amount(self.user_id, create_time=self.today_time)
        # 转入
        transfer_in = get_transfer_in_amount(self.user_id, create_time=self.today_time, transfer_type='spot')

        # 盈亏率
        try:
            today_earnings_ratio = self.today_earnings / (start_usdt_amount + charge_amount + transfer_in)
            INFO.logger.error(f"今日盈亏率：{today_earnings_ratio * Decimal('100.00')}")
        except DivisionByZero:
            INFO.logger.error('除数为0')
            INFO.logger.error(f'今日盈亏率：0')

    # @pytest.mark.skip
    @allure.story("七日盈亏")
    def test_spot_seven_earnings(self):
        # 期末
        end_usdt_amount = get_current_spot_account(self.user_id)[0]
        # todo 期初
        try:
            start_usdt_amount = self.mongo_db.find_and_sort({"userId": self.user_id}, [('window_start', -1)])
            if len(start_usdt_amount) > 0:
                if len(start_usdt_amount) >= 7:
                    start_usdt_amount = Decimal(str(start_usdt_amount[6]['usdtPrice']))
                else:
                    start_usdt_amount = Decimal(str(start_usdt_amount[len(start_usdt_amount) - 1]['usdtPrice']))
            else:
                start_usdt_amount = Decimal('0.0')
        except KeyError:
            start_usdt_amount = Decimal('0.0')
            INFO.logger.error('没有初期数据，请核实')
        # 充值
        charge_amount = get_charge_amount(self.user_id, create_time=self.seven_time)
        # 提现
        withdraw_amount = get_withdraw_amount(self.user_id, create_time=self.seven_time)
        # 转入
        transfer_in = get_transfer_in_amount(self.user_id, create_time=self.seven_time, transfer_type='spot')
        # 转出
        transfer_out = get_transfer_out_amount(self.user_id, create_time=self.seven_time, transfer_type='spot')
        # 计算盈亏
        TestSpotDaysIncome.seven_earnings = end_usdt_amount - start_usdt_amount - (charge_amount - withdraw_amount) - (
                transfer_in - transfer_out)

        INFO.logger.error(f'七日盈亏：{self.seven_earnings}')

    # @pytest.mark.skip
    @allure.story("七日盈亏率")
    def test_spot_seven_earnings_ratio(self):
        # todo 期初
        try:
            start_usdt_amount = self.mongo_db.find_and_sort({"userId": self.user_id}, [('window_start', -1)])
            if len(start_usdt_amount) > 0:
                start_usdt_amount = Decimal(str(start_usdt_amount[0]['usdtPrice']))
            else:
                start_usdt_amount = Decimal('0.0')
        except KeyError:
            start_usdt_amount = Decimal('0.0')
            INFO.logger.error('没有初期数据，请核实')
        # 充值
        charge_amount = get_charge_amount(self.user_id, create_time=self.seven_time)
        # 转入
        transfer_in = get_transfer_in_amount(self.user_id, create_time=self.seven_time, transfer_type='spot')

        # 盈亏率
        try:
            seven_earnings_ratio = self.seven_earnings / (start_usdt_amount + charge_amount + transfer_in)
            INFO.logger.error(f"七日盈亏率：{seven_earnings_ratio * Decimal('100.00')}")
        except DivisionByZero:
            INFO.logger.error('除数为0')
            INFO.logger.error(f'七日盈亏率：0')

    @pytest.mark.skip
    @allure.story("三十日盈亏")
    def test_spot_thirty_earnings(self):
        # 期末
        end_usdt_amount = get_current_spot_account(self.user_id)[0]
        # todo 期初
        try:
            start_usdt_amount = self.mongo_db.find_and_sort({"userId": self.user_id}, [('window_start', -1)])
            if len(start_usdt_amount) > 0:
                if len(start_usdt_amount) >= 30:
                    start_usdt_amount = Decimal(str(start_usdt_amount[29]['usdtPrice']))
                else:
                    start_usdt_amount = Decimal(str(start_usdt_amount[len(start_usdt_amount) - 1]['usdtPrice']))
            else:
                start_usdt_amount = Decimal('0.0')
        except KeyError:
            start_usdt_amount = Decimal('0.0')
            INFO.logger.error('没有初期数据，请核实')
        # 充值
        charge_amount = get_charge_amount(self.user_id, create_time=self.thirty_time)
        # 提现
        withdraw_amount = get_withdraw_amount(self.user_id, create_time=self.thirty_time)
        # 转入
        transfer_in = get_transfer_in_amount(self.user_id, create_time=self.thirty_time, transfer_type='spot')
        # 转出
        transfer_out = get_transfer_out_amount(self.user_id, create_time=self.thirty_time, transfer_type='spot')
        # 计算盈亏
        TestSpotDaysIncome.thirty_earnings = end_usdt_amount - start_usdt_amount - (
                charge_amount - withdraw_amount) - (transfer_in - transfer_out)

        INFO.logger.error(f'30日盈亏：{self.thirty_earnings}')

    @pytest.mark.skip
    @allure.story("三十日盈亏率")
    def test_spot_thirty_earnings_ratio(self):
        # todo 期初
        try:
            start_usdt_amount = self.mongo_db.find_and_sort({"userId": self.user_id}, [('window_start', -1)])
            if len(start_usdt_amount) > 0:
                start_usdt_amount = Decimal(str(start_usdt_amount[0]['usdtPrice']))
            else:
                start_usdt_amount = Decimal('0.0')
        except KeyError:
            start_usdt_amount = Decimal('0.0')
            INFO.logger.error('没有初期数据，请核实')
        # 充值
        charge_amount = get_charge_amount(self.user_id, create_time=self.thirty_time, transfer_type='spot')
        # 转入
        transfer_in = get_transfer_in_amount(self.user_id, create_time=self.thirty_time, transfer_type='spot')

        # 盈亏率
        try:
            thirty_earnings_ratio = self.thirty_earnings / (start_usdt_amount + charge_amount + transfer_in)
            INFO.logger.error(f"30日盈亏率：{thirty_earnings_ratio * Decimal('100.00')}")
        except DivisionByZero:
            INFO.logger.error('除数为0')
            INFO.logger.error(f'30日盈亏率：0')


if __name__ == '__main__':
    pass
