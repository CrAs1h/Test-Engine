# _*_ coding: utf-8 _*_
# Time:     2024/2/26 17:29
# Author:   Otter.Lin
# Describe:
import random
from decimal import InvalidOperation, Decimal
from random import uniform

import allure

from model.superex_big_data import SuperexBigData
from model.superex_trade import SuperexTrade
from model.superex_usercenter import SuperexUsercenter
from utils.context_function.calculate import Calculate
from utils.context_function.calculate import round_
from utils.context_function.context import Context
from utils.context_function.time import TimeUtils
from utils.database.mongo_control import MongoDB
from utils.database.mysql_control import MysqlDB


@allure.epic("现货")
@allure.feature("新的平均价验证")
@allure.severity("normal")
class TestNewAvgPrice:
    # todo 设置用户ID
    user_id = 20221021
    start_time = str(TimeUtils().get_now_time(time_format='D', time_type='datetime'))
    user_avg_list = dict()
    mg = MongoDB('superex', 'user_currency_avg')

    def test_new_avg_price(self):
        # 今日某个用户发生的信息
        record_list = SuperexTrade.spot_finance_record(
            create_time=f">='{self.start_time}'",
            order_by='create_time asc,order_id asc',
            user_id=self.user_id
        )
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

            # 如果没有数据则需要初始化
            if not self.user_avg_list.__contains__(ids):
                TestNewAvgPrice.user_avg_list[ids] = {
                    'amount': 0,
                    'avg': 0,
                    'amount_usdt': 0
                }
            last_avg_price = self.user_avg_list[ids]['avg']
            last_amount = self.user_avg_list[ids]['amount']
            last_amount_usdt = self.user_avg_list[ids]['amount_usdt']

            if operation in [78, 85]:
                # IEO 收入，IEO增加冻结
                # current_price = SuperexBigData.single_currency_ieo(currency=currency)[0]['avg_price']
                """
                新的逻辑会保证IOE都会有价格，只有老的IEO没有价格
                如果财务记录IEO类型没有价格就不会计算直接跳过
                """
                current_price = price
                # 如果等于 0 则跳过
                if current_price == 0:
                    continue
            # 老的类型 [15, 61, 62, 63, 64, 71, 72, 73, 74, 87, 95]
            # TODO 新的类型
            elif operation in [15, 71, 72, 74, 87, 95]:
                try:
                    current_price = SuperexBigData.single_currency_chain_min_price(currency=currency)[0]['avg_price']
                except IndexError:
                    continue
            elif operation in [7, 23, 4, 9]:
                if price != 0:
                    current_price = price
                else:
                    current_price = Calculate().change_usdt_amount(1, currency)
            elif operation in [3, 6, 77, 90, 8, 79, 10, 12, 93, 73, 82]:
                pass
            else:
                continue

            if operation in [3, 6, 77, 90, 8, 79, 10, 12, 93, 73, 82]:
                # 2024-04-03 增加这些类型，只扣减数量，不计算成本价
                last_amount -= abs(amount)
                if last_amount <= 0:
                    last_amount = 0
                    last_avg_price = 0
            else:
                #  计算平均价
                try:
                    last_avg_price = (last_avg_price * last_amount + current_price * amount) / (last_amount + amount)
                    last_amount += amount
                    last_amount_usdt += current_price * amount
                except InvalidOperation:
                    continue

            TestNewAvgPrice.user_avg_list[str(ids)] = {
                'amount': last_amount,
                'avg': last_avg_price,
                'amount_usdt': last_amount_usdt
            }
        print('我的计算结果')
        print(self.user_avg_list)
        self.assert_data(self.user_avg_list)

    def assert_data(self, avg_list: dict):
        for ids, value in avg_list.items():
            mg_data = self.mg.find_one({'_id': str(ids)})
            assert round_(value[''
                                ''], 10) == round_(Decimal(str(mg_data['amount'])), 10)
            assert round_(value['avg'], 10) == round_(Decimal(str(mg_data['avg_usdt'])), 10)

    def test_add_data(self):
        m = MysqlDB()
        price = [0]
        a = [78, 85]
        b = [15, 61, 62, 63, 64, 71, 72, 74, 87, 95]
        c = [7, 23, 82, 84, 88, 3, 4, 6, 11, 13, 14, 22, 91, 92, 9]
        # 如果之前没这个平均价，首次进来就是扣减类型，那么应该不处理
        d = [3, 6, 77, 90, 8, 79, 10, 12, 93, 73, 82]
        currencies = ['btc', 'eth']
        for i in d:
            currency = random.choice(currencies)
            if i in d:
                # 如果是扣减类型要取绝对值然后取负数
                amount = -10
                # amount = round(uniform(-5, 0), 5)
            else:
                amount = round(uniform(2, 5), 5)
            sql = (f"INSERT INTO `superex_trade`.`spot_finance_record` (`id`, `tenant_id`, `user_id`, `order_id`, "
                   f"`symbol`, `currency`, `price`, `operation`, `amount`, `status`, `create_time`, `invitee_id`) "
                   f"VALUES ({Context().get_random_order_no(5)}, 1, 20221021, {Context().get_random_order_no(5)}, "
                   f"'{currency}', '{currency}',{random.choice(price)}, {i}, {amount},"
                   f" 1, '2024-04-12 09:00:00', NULL)")
            m.execute(sql)
            break
    def test_add_data_mongo(self):
        m = MysqlDB()
        price = [10.1231, 10.1, 10.5]
        # user_ids = [20221022, 20221126, 20221133]
        user_ids = [20221022]
        currencies = ['sodi', 'btc', 'thx']
        a = [78, 85]
        b = [15, 61, 62, 63, 64, 71, 72, 73, 74, 87, 95]
        c = [7, 8, 23, 82, 84, 88, 3, 4, 6, 77, 90, 10, 11, 12, 13, 14, 22, 91, 92, 93, 9]
        for _ in range(0, 10):
            coin = random.choice(currencies)
            op = random.choice(a + b + c)
            sql = (f"INSERT INTO `superex_trade`.`spot_finance_record` (`id`, `tenant_id`, `user_id`, `order_id`, "
                   f"`symbol`, `currency`, `price`, `operation`, `amount`, `status`, `create_time`, `invitee_id`) "
                   f"VALUES ({Context().get_random_order_no(5)}, 1, {random.choice(user_ids)}, "
                   f"{Context().get_random_order_no(5)}, "
                   f"'{coin}', '{coin}',{random.choice(price)}, {op}, {round(uniform(2, 5), 5)},"
                   f" 1, '2024-03-28 17:00:00', NULL)")

            m.execute(sql)

    def test_add_user(self):
        m = MysqlDB()
        uids = SuperexUsercenter.user()
        for item in uids:
            uid = item['id']
            sql = f"INSERT INTO `superex_big_data`.`user_hotspot_copy`(`user_id`, `create_time`, `update_time`) VALUES ({uid}, '2024-04-09 09:36:52', '2024-04-09 09:36:52');"
            m.execute(sql)


if __name__ == '__main__':
    pass
