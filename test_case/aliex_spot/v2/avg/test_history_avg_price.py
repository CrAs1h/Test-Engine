# _*_ coding: utf-8 _*_
# Time:     2024/2/26 17:29
# Author:   Otter.Lin
# Describe:
import allure
from decimal import Decimal

from model.superex_big_data import SuperexBigData
from model.superex_trade import SuperexTrade
from utils.database.mongo_control import MongoDB
from decimal import InvalidOperation
from utils.context_function.calculate import Calculate
from utils.context_function.calculate import round_


@allure.epic("现货")
@allure.feature("历史平均价验证")
@allure.severity("normal")
class TestHistoryAvgPrice:
    # todo 设置开始时间
    start_time = '2024-03-27 00:00:00'
    user_avg_list = dict()
    mg = MongoDB('superex', 'user_currency_avg')
    # todo 设置userid
    user_id = 20221133

    def test_history_avg_price(self):
        record_list = SuperexTrade.spot_finance_record(
            create_time=f">='{self.start_time}'",
            order_by='create_time asc',
            user_id=self.user_id,
            symbol='sodi'
        )

        for item in record_list:
            price = item['price']
            user_id = item['user_id']
            currency = item['currency']
            amount = abs(item['amount'])
            status = item['status']
            operation = item['operation']
            create_time = str(item['create_time'])
            if currency == 'usdt' or status == 0:
                continue

            ids = str(user_id) + '_' + currency
            print(item['id'])
            # if operation in [7, 8, 23, 82, 84, 88, 3, 4, 6, 77, 90, 10, 11, 12, 13, 14, 22, 91, 92, 93, 9]:
            #     # K线
            #     try:
            #         current_price = SuperexBigData.single_currency_k_line(
            #             pre_currency=currency,
            #             target_currency='usdt',
            #             type=1,
            #             create_time=create_time[:11] + '00:00:00',
            #             _is_print=False
            #         )[0]['open_price']
            #     except IndexError:
            #         try:
            #             current_price = SuperexBigData.single_currency_k_line(
            #                 pre_currency=currency,
            #                 target_currency='usdt',
            #                 order_by='id asc',
            #                 type=1,
            #                 limit='10',
            #                 _is_print=False
            #             )[0]['open_price']
            #         except IndexError:
            #             continue
            if operation in [7, 23, 4, 9]:
                if price != 0:
                    current_price = price
                else:
                    current_price = Calculate().change_usdt_amount(1, currency)
            elif operation in [78, 85]:
                current_price = price
                # 如果等于 0 则跳过
                if current_price == 0:
                    continue
            elif operation in [15, 71, 72, 74, 87, 95]:
                try:
                    current_price = SuperexBigData.single_currency_chain_min_price(currency=currency)[0]['avg_price']
                except IndexError:
                    continue
            else:
                continue

            if not self.user_avg_list.__contains__(ids):
                TestHistoryAvgPrice.user_avg_list[ids] = {
                    'amount': 0,
                    'amount_usdt': 0,
                    'avg': 0
                }

            last_avg_price = self.user_avg_list[ids]['avg']
            last_amount = self.user_avg_list[ids]['amount']
            last_amount_usdt = self.user_avg_list[ids]['amount_usdt']

            if operation in [3, 6, 77, 90, 8, 79, 10, 12, 93, 73]:
                """
                2024-04-03 增加这些类型，只扣减数量，不计算成本价
                """
                last_amount -= amount
            else:
                #  计算品均价
                try:
                    last_avg_price = (last_avg_price * last_amount + current_price * amount) / (last_amount + amount)
                except InvalidOperation:
                    continue

                last_amount += amount
                last_amount_usdt += current_price * amount

            TestHistoryAvgPrice.user_avg_list[str(ids)] = {
                'amount': last_amount,
                'avg': last_avg_price,
                'amount_usdt': last_amount_usdt
            }
        print(self.user_avg_list)
        print(len(self.user_avg_list))
        self.assert_data(self.user_avg_list)

    def assert_data(self, avg_list: dict):
        for ids, value in avg_list.items():
            print(ids,value)
            mg_data = self.mg.find_one({'_id': str(ids)})
            assert round_(value['avg'], 8) == round_(Decimal(str(mg_data['avg_usdt'])), 8)
            assert round_(value['amount'], 8) == round_(Decimal(str(mg_data['amount'])), 8)
            # assert round_(value['amount_usdt'], 8) == round_(Decimal(str(mg_data['amount_usdt'])), 8)


if __name__ == '__main__':
    pass
