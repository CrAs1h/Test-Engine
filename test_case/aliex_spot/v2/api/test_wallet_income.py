# _*_ coding: utf-8 _*_
# Time:     2023/12/1 17:57
# Author:   Otter.Lin
# Describe:
from decimal import DivisionByZero

import allure
from requests import get

from test_case.aliex_spot.account_utils import *
from utils.context_function.calculate import round_
from utils.context_function.time import TimeUtils


@allure.epic("现货")
@allure.feature("盈亏分析")
@allure.severity("critical")
class TestWalletIncome:
    # todo
    user_id = 20221002
    base_url = 'http://192.168.66.166:31445'

    today = TimeUtils().calculate_time(time_format='D', time_type='datetime')
    today_utc = TimeUtils().calculate_time(today, time_format='h', time_type='datetime', hours=-8)

    @allure.story("钱包今日盈亏、盈亏率")
    def test_wallet_today_earnings(self):
        # 期末
        end = get_wallet_account(self.user_id)

        # 期初
        mongo_db = MongoDB('superex', 'user_assets_statistics_wallet_day')
        start_info = mongo_db.find({"user_id": self.user_id, "create_time": self.today_utc})
        if len(start_info) == 1:
            start = Decimal(str(start_info[0]['total_usdt']))
        else:
            start = Decimal('0.0')

        # 充值
        charge_amount = get_charge_amount(self.user_id, update_time=str(self.today),is_free_account=True)
        # 提现
        withdraw_amount = get_withdraw_amount(self.user_id, update_time=str(self.today),is_free_account=True)
        # 未实现盈亏
        position = Decimal(str(get_swap_position_amount(self.user_id)[0]))

        # 计算盈亏
        today_earnings = end - start - (charge_amount - withdraw_amount) + position

        # 盈亏率
        try:
            today_earnings_ratio = today_earnings / (start + charge_amount + position) * Decimal('100')
        except DivisionByZero:
            today_earnings_ratio = 0

        self.assert_data(today_earnings, today_earnings_ratio, 1)

    @allure.story("7盈亏、盈亏率")
    def test_spot_seven_earnings(self):
        mongo_db = MongoDB('superex', 'user_assets_statistics_wallet_seven')
        result = mongo_db.find_and_sort({"user_id": self.user_id, "create_time": self.today_utc},
                                        [('create_time', -1)])

        try:
            income = Decimal(result[0]['profit_and_loss'])
            ratio = Decimal(result[0]['profit_and_loss_ratio'])
        except IndexError:
            income, ratio = (0, 0)

        self.assert_data(income, ratio, 7)

    @allure.story("30日盈亏、盈亏率")
    def test_spot_thirty_earnings(self):
        mongo_db = MongoDB('superex', 'user_assets_statistics_wallet_thirty')
        result = mongo_db.find_and_sort({"user_id": self.user_id, "create_time": self.today_utc},
                                        [('create_time', -1)])

        try:
            income = Decimal(result[0]['profit_and_loss'])
            ratio = Decimal(result[0]['profit_and_loss_ratio'])
        except IndexError:
            income, ratio = (0, 0)

        self.assert_data(income, ratio, 30)

    def assert_data(self, income, ratio, _type):
        """
        :param income:
        :param ratio:
        :param _type: 1 今日   7 七日  30 三十日
        :return:
        """
        # 脚本的计算结果
        INFO.logger.info('')
        INFO.logger.error(f"盈亏：{income} >>> 盈亏率：{ratio} >>> ")

        # 【老】接口返回结果
        headers = {'userId': str(self.user_id), 'language': 'zh-TC'}
        result = get(
            url=self.base_url + f'/v3/user/wallet/assets/trend/chart?type={_type}&page=1&pageSize=10', headers=headers
        ).json()['data']
        INFO.logger.info(result)

        if len(result) == 1:
            r_income = Decimal(str(result[0]['profitAndLoss']))
            r_ratio = Decimal(str(result[0]['profitAndLossRatio']))
            INFO.logger.error(f"时间：{TimeUtils.time_conversion(result[0]['windowStart'])}")
            INFO.logger.error(f"盈亏：{r_income} >>> 盈亏率：{r_ratio} >>> 类型：{result[0]['type']}")
        else:
            r_income, r_ratio = (0, 0)
            INFO.logger.error('接口没有查询到盈亏数据')

        # 断言
        assert round_(r_income, 6, 2) == round_(income, 6, 2)
        assert round_(r_ratio, 6, 2) == round_(ratio, 6, 2)

    def setup(self):
        INFO.logger.info('')
        INFO.logger.info('*' * 20 + 'start' + '*' * 20)

    def teardown(self):
        INFO.logger.info('*' * 20 + 'end' + '*' * 20)


if __name__ == '__main__':
    pass
