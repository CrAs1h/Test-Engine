# _*_ coding: utf-8 _*_
# Time:     2023/12/1 17:57
# Author:   Otter.Lin
# Describe:
from decimal import DivisionByZero, InvalidOperation

import allure

from test_case.aliex_spot.account_utils import *
from model.superex_big_data import SuperexBigData
from utils.database.redshift import RedShift


@allure.epic("现货")
@allure.feature("盈亏分析")
@allure.severity("critical")
class TestSpotCoinIncome:
    r = RedShift()
    user_id = 20221021
    # 需要补充这些信息
    currency = 'btc'
    # base_url = 'http://172.16.85.217:51102'
    base_url = 'http://192.168.10.223:51102'
    before_amount = Decimal('1')
    before_avg_price = Decimal('50000.00000000000000000000')
    header = {
        "userId": str(user_id),
        "language": 'zh-TC'
    }
    yesterday_time = TimeUtils.calculate_later_datetime(days=-1)[:10] + ' 00:00:00'
    today_time = TimeUtils.calculate_later_datetime()[:10]
    # 给充值划转用
    today_time_ = TimeUtils.calculate_later_datetime()[:10] + ' 00:00:00'
    current_price = Calculate().change_usdt_amount(1, str(currency))

    @allure.story("单币种 - 累计盈亏")
    def test_spot_coin_earnings(self):

        current_number = SuperexTrade.spot_user_assets(user_id=self.user_id, currency=self.currency)[0]['available']
        db_avg = SuperexBigData.user_currency_avg(user_id=self.user_id, currency=self.currency)[0]['avg_usdt']
        # 计算平均价
        _avg_price = avg_price(self.user_id, self.before_amount, self.before_avg_price, self.currency,
                               self.yesterday_time)
        INFO.logger.error(f'当前平均价：{_avg_price}')
        INFO.logger.warning(f'数据平均价：{db_avg}')

        earnings = (self.current_price - _avg_price) * current_number
        INFO.logger.error(f'累计收益：{earnings}')
        ratio = (self.current_price - _avg_price) / _avg_price
        INFO.logger.error(f"累计收益率：{ratio * Decimal('100.00')} %")

        result = get(url=self.base_url + '/v3/user/spot/currency/assets/trend/chart', headers=self.header).json()
        for item in result['data']:
            if item['currency'] == self.currency:
                INFO.logger.warning(f"累计收益：{item['profitAndLoss']}")
                INFO.logger.warning(f"累计收益率：{item['profitAndLossRatio']} %")
                INFO.logger.warning(str(item))

    def test_all_coin(self):
        assets_list = SuperexTrade.spot_user_assets(user_id=self.user_id)
        result = get(url=self.base_url + '/v3/user/spot/currency/assets/trend/chart', headers=self.header).json()

        # 获取当前现货资产
        spot_amount_result = get_spot_amount(self.user_id, False)

        for assets in assets_list:

            currency = assets['currency']
            available = assets['available'] + assets['frozen']
            # 获取最新价
            current_price = Calculate().change_usdt_amount(1, str(currency))

            # 跳过不计算的币种
            if available == Decimal('0.0') or currency == 'usdt':
                continue

            # 获取数据库的平均价
            try:
                db_avg = SuperexBigData.user_currency_avg(user_id=self.user_id, currency=currency)[0]['avg_usdt']
            except IndexError:
                db_avg = Decimal('0.0')

            # 获取 0 点币种资产信息
            zero_asset_result = self.r.query(f"select sum(amount) as amount, sum(usdt_price) as usdt_price "
                                             f"from warehouse.assets_detail "
                                             f"where user_id={self.user_id} and operation in (1,7,8) "
                                             f"and currency='{currency}'"
                                             f"and create_time_key='{self.today_time}'")

            if zero_asset_result[0]['usdt_price'] is None:
                zero_asset = Decimal('0.0')
            else:
                zero_asset = zero_asset_result[0]['usdt_price']

            # 获取当前币种资产
            spot_amount = spot_amount_result[currency]['usdt']

            # 获取划转充提
            charge = get_charge_amount(self.user_id, self.today_time_, False)
            if not dict(charge).__contains__(currency):
                charge = Decimal('0.0')
            else:
                charge = charge[currency]['usdt']

            withdraw = get_withdraw_amount(self.user_id, self.today_time_, False)
            if not dict(withdraw).__contains__(currency):
                withdraw = Decimal('0.0')
            else:
                withdraw = withdraw[currency]['usdt']

            transfer_in = get_transfer_in_amount(self.user_id, self.today_time_, 'spot', False)
            if not dict(transfer_in).__contains__(currency):
                transfer_in = Decimal('0.0')
            else:
                transfer_in = transfer_in[currency]['usdt']

            transfer_out = get_transfer_out_amount(self.user_id, self.today_time_, 'spot', False)
            if not dict(transfer_out).__contains__(currency):
                transfer_out = Decimal('0.0')
            else:
                transfer_out = transfer_out[currency]['usdt']

            # 开始打印日志
            INFO.logger.error('')
            INFO.logger.error('当前币种' + currency)

            # 我的预期结果 - 今日盈亏
            # 币种当前现货账户资产 - 币种今日 0 点现货账户资产 - 该币种今日在现货账户中的净充值和净划入
            today_earnings = spot_amount - zero_asset - charge + withdraw - transfer_in + transfer_out
            # 今日盈亏率
            try:
                today_earnings_ratio = today_earnings / (zero_asset + charge + transfer_in)
            except (DivisionByZero, InvalidOperation):
                today_earnings_ratio = Decimal('0.0')
            INFO.logger.error(f'今日盈亏：{today_earnings}')
            INFO.logger.error(f"今日盈亏率：{today_earnings_ratio * Decimal('100.00')} %")
            # 接口返回的结果 - 今日盈亏率
            for item in result['data']:
                if item['currency'] == currency:
                    INFO.logger.error(f"今日盈亏：{item['profitAndLossDay']}")
                    INFO.logger.error(f"今日盈亏率：{item['profitAndLossRatioDay']} %")

            # 我的预期结果 - 累计盈亏率
            earnings = (current_price - db_avg) * available
            INFO.logger.error(f'累计收益：{earnings}')
            try:
                ratio = (current_price - db_avg) / db_avg
            except (DivisionByZero, InvalidOperation):
                ratio = Decimal('0.0')
            INFO.logger.error(f"累计收益率：{ratio * Decimal('100.00')} %")

            # 接口返回的结果 - 累计盈亏率
            for item in result['data']:
                if item['currency'] == currency:
                    INFO.logger.error(f"累计收益：{item['profitAndLoss']}")
                    INFO.logger.error(f"累计收益率：{item['profitAndLossRatio']} %")


if __name__ == '__main__':
    pass
