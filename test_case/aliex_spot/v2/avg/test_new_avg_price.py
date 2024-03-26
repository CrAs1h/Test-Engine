# _*_ coding: utf-8 _*_
# Time:     2024/2/26 17:29
# Author:   Otter.Lin
# Describe:
import allure
from decimal import InvalidOperation, Decimal

from model.superex_big_data import SuperexBigData
from model.superex_trade import SuperexTrade
from utils.database.mongo_control import MongoDB
from utils.context_function.time import TimeUtils
from utils.context_function.calculate import Calculate
from utils.context_function.calculate import round_


@allure.epic("现货")
@allure.feature("新的平均价验证")
@allure.severity("normal")
class TestNewAvgPrice:
    start_time = str(TimeUtils().get_now_time(time_format='D', time_type='datetime'))
    user_avg_list = dict()
    user_id = 20221021
    mg = MongoDB('superex', 'user_currency_avg')

    def test_new_avg_price(self):
        # 今日某个用户发生的信息
        record_list = SuperexTrade.spot_finance_record(create_time=f">='{self.start_time}'", order_by='create_time asc',
                                                       user_id=self.user_id)
        for item in record_list:
            user_id = item['user_id']
            currency = item['currency']
            amount = abs(item['amount'])
            price = item['price']
            status = item['status']
            operation = item['operation']
            if currency == 'usdt' or status == 0 or amount == 0:
                continue

            ids = str(user_id) + '_' + currency

            if operation in [78, 85]:
                # IEO 收入，IEO增加冻结
                try:
                    current_price = SuperexBigData.single_currency_ieo(currency=currency)[0]['avg_price']
                except IndexError:
                    continue
            elif operation in [15, 61, 62, 63, 64, 71, 72, 73, 74, 87, 95]:
                try:
                    current_price = SuperexBigData.single_currency_chain_min_price(currency=currency)[0]['avg_price']
                except IndexError:
                    continue
            else:
                if operation in [7, 8, 23, 82, 84, 88, 3, 4, 6, 77, 90, 10, 11, 12, 13, 14, 22, 91, 92, 93, 9]:
                    current_price = Calculate().change_usdt_amount(1, currency)
                else:
                    continue

            if not self.user_avg_list.__contains__(ids):
                TestNewAvgPrice.user_avg_list[ids] = {
                    'amount': 0,
                    'avg': 0,
                    'amount_usdt': 0
                }

            last_avg_price = self.user_avg_list[ids]['avg']
            last_amount = self.user_avg_list[ids]['amount']
            last_amount_usdt = self.user_avg_list[ids]['amount_usdt']

            #  计算品均价
            try:
                last_avg_price = (last_avg_price * last_amount + current_price * amount) / (last_amount + amount)
            except InvalidOperation:
                continue

            last_amount += amount
            last_amount_usdt += current_price * amount

            TestNewAvgPrice.user_avg_list[str(ids)] = {
                'amount': last_amount,
                'avg': last_avg_price,
                'amount_usdt': last_amount_usdt
            }
        print(self.user_avg_list)
        self.assert_data(self.user_avg_list)

    def assert_data(self, avg_list: dict):
        for ids, value in avg_list.items():
            mg_data = self.mg.find_one({'_id': str(ids)})
            assert round_(value['avg'], 10) == round_(Decimal(str(mg_data['avg_usdt'])), 10)
            assert round_(value['amount'], 10) == round_(Decimal(str(mg_data['amount'])), 10)

    def test_add_data(self):
        from utils.database.mysql_control import MysqlDB
        from utils.context_function.context import Context
        from random import uniform
        m = MysqlDB()
        for i in [78, 85]:
            # for i in [15,71,72,73,74,87,78,85]:
            sql = (f"INSERT INTO `superex_trade`.`spot_finance_record` (`id`, `tenant_id`, `user_id`, `order_id`, "
                   f"`symbol`, `currency`, `price`, `operation`, `amount`, `status`, `create_time`, `invitee_id`) "
                   f"VALUES ({Context().get_random_order_no(5)}, 1, 20221021, {Context().get_random_order_no(5)}, "
                   f"'ltc', 'ltc', 0.000000000000, {i}, {round(uniform(2, 5), 5)}, 1, '2024-02-29 15:50:54', NULL)")
            m.execute(sql)


if __name__ == '__main__':
    pass
