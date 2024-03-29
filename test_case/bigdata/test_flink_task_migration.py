# _*_ coding: utf-8 _*_
# Time:     2024/3/29 10:49
# Author:   Otter.Lin
# Describe: frank 的数据迁移任务
import allure

from utils.context_function.time import TimeUtils
from utils.database.impala import Impala
from utils.context_function.calculate import Calculate
from utils.logging.log_decorator import INFO

from model.superex_trade import SuperexTrade
from model.superex_big_data import SuperexBigData


@allure.epic("大数据")
@allure.feature("数据迁移")
@allure.severity("Flink任务迁移")
class TestFlinkTaskMigration:
    # 手续费累计资产
    fee_assets = dict()

    def setup_class(self):
        self.yesterday_time = TimeUtils().calculate_time(time_format='D', time_type='datetime', days=-1)
        self.today_time = TimeUtils().get_now_time('D', 'datetime')
        self.imp = Impala('ads')
        self.current_hours = str(TimeUtils().get_now_time('h', 'datetime'))
        self.previous_hours = str(TimeUtils().calculate_time(time_type='datetime', time_format='h', hours=-1))

    @allure.story("平台手续费统计结果表")
    def test_platform_fee_sum(self):
        temp = {
            'spot': 0,
            'spot_usdt': 0,
            'swap': 0,
            'swap_usdt': 0,
            'wallet': 0,
            'wallet_usdt': 0,
        }
        # 获取手续费
        spot_result = SuperexTrade().spot_finance_record(
            create_time=f"> '{self.today_time}'",
            status=1,
            operation=6,
        )
        swap_result = SuperexTrade().swap_front_finance_record(
            create_time=f"> '{self.today_time}'",
            status=1,
            operation='in (5,6)'
        )
        wallet_result = SuperexTrade().user_currency_order(
            update_time=f"> '{self.today_time}'",
            type=2,
            status=2
        )
        self.add_data(spot_result, 1)
        self.add_data(swap_result, 2)
        self.add_data(wallet_result, 3)
        # 我计算的结果
        INFO.logger.info('我的计算结果：')
        INFO.logger.info(self.fee_assets)

        # 开始断言
        for currency, value in self.fee_assets.items():
            # frank 计算出来的结果
            imp_result = self.imp.query(
                f"SELECT * FROM `ads`.`ads_platform_fee_statistics` "
                f"where dt='{self.today_time[:10]}' and currecy='{currency}'"
            )
            if len(imp_result) > 0:
                for name in temp.keys():
                    try:
                        _sum = value[name]
                    except KeyError:
                        _sum = 0
                    finally:
                        assert imp_result[0][]

            else:
                raise AssertionError(f'无法查询到imp的数据结果')
        # wade 计算出来的结果
        bigdata_result = SuperexBigData().platform_fee_sum(
            window_start=self.today_time,
            currency='usdt'
        )

    def add_data(self, order_list: list, order_type: int = 1):
        """
        :param order_list:
        :param order_type:
        :return:
        """
        for order in order_list:
            if order_type == 1:
                # 现货
                currency = order['currency']
                amount = abs(order['amount'])
                usdt_amount = Calculate().change_usdt_amount(amount, currency)
                if self.fee_assets.__contains__(currency):
                    if TestFlinkTaskMigration.fee_assets[currency].__contains__('spot'):
                        TestFlinkTaskMigration.fee_assets[currency]['spot'] = self.fee_assets[currency]['spot'] + amount
                        TestFlinkTaskMigration.fee_assets[currency]['spot_usdt'] = self.fee_assets[currency][
                                                                                       'spot_usdt'] + usdt_amount
                    else:
                        TestFlinkTaskMigration.fee_assets[currency]['spot'] = amount
                        TestFlinkTaskMigration.fee_assets[currency]['spot_usdt'] = usdt_amount
                else:
                    TestFlinkTaskMigration.fee_assets[currency] = dict()
                    TestFlinkTaskMigration.fee_assets[currency]['spot'] = amount
                    TestFlinkTaskMigration.fee_assets[currency]['spot_usdt'] = usdt_amount
            elif order_type == 2:
                # 合约
                currency = str(order['symbol']).split('_')[1]
                amount = abs(order['amount'])
                usdt_amount = Calculate().change_usdt_amount(amount, currency)
                if self.fee_assets.__contains__(currency):
                    if TestFlinkTaskMigration.fee_assets[currency].__contains__('swap'):
                        TestFlinkTaskMigration.fee_assets[currency]['swap'] = self.fee_assets[currency]['swap'] + amount
                        TestFlinkTaskMigration.fee_assets[currency]['swap_usdt'] = self.fee_assets[currency][
                                                                                       'swap_usdt'] + usdt_amount
                    else:
                        TestFlinkTaskMigration.fee_assets[currency]['swap'] = amount
                        TestFlinkTaskMigration.fee_assets[currency]['swap_usdt'] = usdt_amount
                else:
                    TestFlinkTaskMigration.fee_assets[currency] = dict()
                    TestFlinkTaskMigration.fee_assets[currency]['swap'] = amount
                    TestFlinkTaskMigration.fee_assets[currency]['swap_usdt'] = usdt_amount
            elif order_type == 3:
                # 钱包
                currency = str(order['currency']).split('_')[1]
                amount = abs(order['fee'])
                price = order['new_price']
                usdt_amount = amount * price
                if self.fee_assets.__contains__(currency):
                    if TestFlinkTaskMigration.fee_assets[currency].__contains__('wallet'):
                        TestFlinkTaskMigration.fee_assets[currency]['wallet'] = self.fee_assets[currency][
                                                                                    'wallet'] + amount
                        TestFlinkTaskMigration.fee_assets[currency]['wallet_usdt'] = self.fee_assets[currency][
                                                                                         'wallet_usdt'] + usdt_amount
                    else:
                        TestFlinkTaskMigration.fee_assets[currency]['wallet'] = amount
                        TestFlinkTaskMigration.fee_assets[currency]['wallet_usdt'] = usdt_amount
                else:
                    TestFlinkTaskMigration.fee_assets[currency] = dict()
                    TestFlinkTaskMigration.fee_assets[currency]['wallet'] = amount
                    TestFlinkTaskMigration.fee_assets[currency]['wallet_usdt'] = usdt_amount
            else:
                raise ValueError('order_type maybe in 1,2,3')


if __name__ == '__main__':
    pass
