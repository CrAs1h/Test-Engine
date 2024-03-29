# _*_ coding: utf-8 _*_
# Time:     2024/1/26 11:57
# Author:   Otter.Lin
# Describe:
from decimal import DivisionByZero, InvalidOperation

from requests import get
import allure

from test_case.aliex_spot.account_utils import *
from model.superex_big_data import SuperexBigData
from utils.database.mongo_control import MongoDB
from utils.context_function.calculate import round_


@allure.epic("现货")
@allure.feature("盈亏分析")
@allure.severity("critical")
class TestSpotCoinIncome:
    mg = MongoDB('superex', 'user_assets_detail')
    # 需要补充这些信息
    user_id = 20221021

    currency = 'trx'
    # base_url = 'http://172.16.85.217:51102'
    # 开发
    base_url = 'http://192.168.10.223:51102'
    before_amount = Decimal('1')
    before_avg_price = Decimal('1')
    header = {
        "userId": str(user_id),
        "language": 'zh-TC'
    }
    today = TimeUtils.get_now_time(time_format='D', time_type='datetime')
    yesterday = str(TimeUtils().calculate_time(time_format='D', time_type='datetime', days=-1))
    today_utc = TimeUtils().calculate_time(today, time_type='datetime', hours=-8)

    current_price = Calculate().change_usdt_amount(1, str(currency))

    @allure.story("单币种 - 累计盈亏/率 & 平均价计算")
    def test_spot_coin_earnings(self):
        current_number = SuperexTrade.spot_user_assets(user_id=self.user_id, currency=self.currency)[0]['available']
        mg = MongoDB('superex', 'user_currency_avg')
        # db_avg = SuperexBigData.user_currency_avg(user_id=self.user_id, currency=self.currency)[0]['avg_usdt']
        db_avg = mg.find_one({"user_id": 1})
        # 计算平均价
        _avg_price = avg_price(self.user_id, self.before_amount, self.before_avg_price, self.currency, self.yesterday)

        INFO.logger.info(f'PY 当前平均价：{_avg_price}')
        INFO.logger.info(f'DB 数据平均价：{db_avg}')

        # 计算盈亏
        # 累计盈亏 = (当前价格 - 平均价) * 当前数量
        earnings = (self.current_price - _avg_price) * current_number
        # 累计盈亏率 = （当前价格 - 平均价） / 平均价
        ratio = round_((self.current_price - _avg_price) / _avg_price, 4)

        INFO.logger.error(f'PY 累计收益：{earnings}')
        INFO.logger.error(f"DB 累计收益率：{ratio * Decimal('100.00')} %")

        result = get(url=self.base_url + '/v3/user/spot/currency/assets/trend/chart', headers=self.header).json()

        for item in result['data']:
            INFO.logger.info(f"PY 累计收益：{item['profitAndLoss']}")
            INFO.logger.info(f"DB 累计收益率：{item['profitAndLossRatio']} %")

    @allure.story("单币种 - 今日盈亏/率")
    def test_all_coin(self):

        result = get(url=self.base_url + '/v3/user/spot/currency/assets/trend/chart', headers=self.header).json()

        # 获取当前现货资产 包括 ET SCS 和冻结
        spot_amount_result = self.get_spot_all_coin()

        for currency, account in spot_amount_result.items():

            # 当前资产
            amount_usdt = account['usdt']
            # 跳过不计算的币种
            if account['amount'] == Decimal('0.0') or currency == 'usdt':
                continue
            if currency == 'trx':
                pass
            # 获取最新价
            new_currency_price = Calculate().change_usdt_big_data(1, currency)

            # 获取数据库的平均价
            try:
                db_avg = SuperexBigData.user_currency_avg(user_id=self.user_id, currency=currency)[0]['avg_usdt']
            except IndexError:
                db_avg = Decimal('0.0')

            # 获取 0 点币种资产信息
            zero_assets_list = self.mg.find({
                "user_id": self.user_id,
                "currency": str(currency),
                "type": {"$in": [1, 7, 8]},
                "create_time": self.today_utc
            })

            # 合计零点资产
            zero_asset = Decimal('0')
            for item in zero_assets_list:
                zero_asset += Decimal(item['amount_usdt'])

            # 获取划转充提
            charge = get_charge_amount(self.user_id, str(self.today), False)
            if not dict(charge).__contains__(currency):
                charge = Decimal('0.0')
            else:
                charge = charge[currency]['usdt']

            withdraw = get_withdraw_amount(self.user_id, str(self.today), False)
            if not dict(withdraw).__contains__(currency):
                withdraw = Decimal('0.0')
            else:
                withdraw = withdraw[currency]['usdt']

            transfer_in = get_transfer_in_amount(self.user_id, str(self.today), 'spot', False)
            if not dict(transfer_in).__contains__(currency):
                transfer_in = Decimal('0.0')
            else:
                transfer_in = transfer_in[currency]['usdt']

            transfer_out = get_transfer_out_amount(self.user_id, str(self.today), 'spot', False)
            if not dict(transfer_out).__contains__(currency):
                transfer_out = Decimal('0.0')
            else:
                transfer_out = transfer_out[currency]['usdt']

            # 获取买卖数据
            buy, shell = get_spot_trade(self.user_id, currency)
            # 开始打印日志
            INFO.logger.error('')
            INFO.logger.error('当前币种：' + currency)

            # 今日盈亏 = 币种当前现货账户资产 - 币种今日 0 点现货账户资产 - 该币种今日在现货账户中的净充值和净划入 - 净买卖
            today_earnings = amount_usdt - zero_asset - charge + withdraw - transfer_in + transfer_out - buy + shell
            # 今日盈亏率 = 今日盈亏 /（初始资产 (当日零点) + 流入 ）
            try:
                today_earnings_ratio = round_(
                    today_earnings / (zero_asset + charge + transfer_in + buy) * Decimal('100.00'), 2)
            except (DivisionByZero, InvalidOperation):
                today_earnings_ratio = Decimal('0.0')

            INFO.logger.error(f'PY 今日盈亏：{today_earnings}')
            INFO.logger.error(f"PY 今日盈亏率：{today_earnings_ratio}%")
            # 接口返回的结果 - 今日盈亏率
            for item in result['data']:
                if item['currency'] == currency:
                    INFO.logger.error(f"DB 今日盈亏：{item['profitAndLossDay']}")
                    INFO.logger.error(f"DB 今日盈亏率：{item['profitAndLossRatioDay']}%")

            # 我的预期结果 - 累计盈亏率
            earnings = (new_currency_price - db_avg) * account['amount']
            INFO.logger.error(f'PY 累计收益：{earnings}')
            try:
                ratio = round_((new_currency_price - db_avg) / db_avg * Decimal('100.00'), 2)
            except (DivisionByZero, InvalidOperation):
                ratio = Decimal('0.0')
            INFO.logger.error(f"PY 累计收益率：{ratio}%")

            # 接口返回的结果 - 累计盈亏率
            for item in result['data']:
                if item['currency'] == currency:
                    INFO.logger.error(f"DB 累计收益：{item['profitAndLoss']}")
                    INFO.logger.error(f"DB 累计收益率：{item['profitAndLossRatio']}%")

    def get_spot_all_coin(self):
        """
        合并三个资产
        :return:
        """
        spot_list = get_spot_amount(self.user_id, False)
        et_list = get_et_rewards_amount(self.user_id, False)
        scs_list = get_scs_amount(self.user_id, False)

        for currency, account in et_list.items():
            if spot_list.__contains__(str(currency)):
                spot_list[currency]['amount'] = spot_list[currency]['amount'] + account['amount']
                spot_list[currency]['usdt'] = spot_list[currency]['usdt'] + account['usdt']
                spot_list[currency]['btc'] = spot_list[currency]['btc'] + account['btc']

        for currency, account in scs_list.items():
            if spot_list.__contains__(str(currency)):
                spot_list[currency]['amount'] = spot_list[currency]['amount'] + account['amount']
                spot_list[currency]['usdt'] = spot_list[currency]['usdt'] + account['usdt']
                spot_list[currency]['btc'] = spot_list[currency]['btc'] + account['btc']

        return spot_list


if __name__ == '__main__':
    pass
