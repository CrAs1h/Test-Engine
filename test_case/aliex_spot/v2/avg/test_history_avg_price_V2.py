# _*_ coding: utf-8 _*_
# Time:     2024/4/8 17:29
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
from utils.database.impala import Impala
from utils.logging.log_decorator import INFO


@allure.epic("现货")
@allure.feature("历史平均价验证")
@allure.severity("normal")
class TestHistoryAvgPrice:
    imp = Impala('ods')
    # todo 设置开始时间
    start_time = '2023-03-02 00:00:00'
    user_avg_list = dict()
    mg = MongoDB('superex', 'user_currency_avg')
    # todo 设置userid
    user_id = 20221021
    currency = 'et'

    def test_history_avg_price(self):
        # record_list = SuperexTrade.spot_finance_record(
        #     create_time=f">='{self.start_time}'",
        #     order_by='id asc',
        #     user_id=self.user_id,
        #     symbol=f'{self.currency}'
        # )
        record_list = self.imp.query(
            sql=f" select * from ods. ods_superex_trade_spot_finance_record "
                f"where create_time>='{self.start_time}' "
                f"and user_id={self.user_id} "
                f"and currency='{self.currency}' "
                f"order by id asc",
            is_print=True
        )
        min_price = SuperexBigData.single_currency_chain_min_price(currency=self.currency, _is_print=False)[0][
            'avg_price']
        for item in record_list:
            price = item['price']
            user_id = item['user_id']
            currency = item['currency']
            amount = abs(item['amount'])
            status = item['status']
            operation = item['operation']
            create_time = str(item['create_time'])

            # todo 2024-4-8 开发说去掉状态字段 finance_record_id = '2024040110592205576'
            if currency == 'usdt':
                continue

            ids = str(user_id) + '_' + currency

            # 初始化数据
            if not self.user_avg_list.__contains__(ids):
                TestHistoryAvgPrice.user_avg_list[ids] = {
                    'amount': 0,
                    'amount_usdt': 0,
                    'avg': 0
                }
            last_avg_price = self.user_avg_list[ids]['avg']
            last_amount = self.user_avg_list[ids]['amount']
            last_amount_usdt = self.user_avg_list[ids]['amount_usdt']

            # 主处理逻辑
            if operation in [7, 23, 4, 9, 78, 85]:
                current_price = price
                if current_price == 0:
                    continue
            elif operation in [15, 71, 72, 74, 87, 95]:
                if price < 0:
                    continue
                current_price = min_price
            elif operation in [3, 6, 77, 90, 8, 79, 10, 12, 93, 73, 82]:
                pass
            else:
                continue

            if operation in [3, 6, 77, 90, 8, 79, 10, 12, 93, 73, 82]:
                # 2024-04-03 增加这些类型，只扣减数量，不计算成本价
                last_amount += -1 * abs(amount)
                if last_amount < 0:
                    last_amount = 0
            else:
                #  计算品均价
                try:
                    last_avg_price = (last_avg_price * last_amount + current_price * amount) / (last_amount + amount)
                    last_amount += amount
                    last_amount_usdt += current_price * amount
                except InvalidOperation:
                    # pass
                    continue

            TestHistoryAvgPrice.user_avg_list[str(ids)] = {
                'amount': last_amount,
                'avg': last_avg_price,
                'amount_usdt': last_amount_usdt
            }
        self.assert_data(self.user_avg_list)

    def assert_data(self, avg_list: dict):
        for ids, value in avg_list.items():
            print(ids, value)
            mg_data = self.mg.find_one({'_id': str(ids)})
            print(mg_data)
            assert round_(value['amount'], 8) == round_(Decimal(str(mg_data['amount'])), 8)
            assert round_(value['avg'], 8) == round_(Decimal(str(mg_data['avg_usdt'])), 8)


if __name__ == '__main__':
    pass
