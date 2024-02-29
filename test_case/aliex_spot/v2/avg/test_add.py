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

    def test_add_data(self):
        from utils.database.mysql_control import MysqlDB
        from utils.context_function.context import Context
        from random import uniform, choice
        m = MysqlDB()
        for _ in range(0, 100):
            op = [15, 61, 62, 63, 64, 71, 72, 73, 74, 87, 95, 78, 85, 7, 8, 23, 82, 84, 88, 3, 4, 6, 77, 90, 10, 11, 12,
                  13, 14, 22, 9]
            currency_list = ['eth', 'ltc', 'btc', 'et']

            o = choice(op)
            c = choice(currency_list)

            sql = (f"INSERT INTO `superex_trade`.`spot_finance_record` (`id`, `tenant_id`, `user_id`, `order_id`, "
                   f"`symbol`, `currency`, `price`, `operation`, `amount`, `status`, `create_time`, `invitee_id`) "
                   f"VALUES ({Context().get_random_order_no(5)}, 1, 20221021, {Context().get_random_order_no(5)}, "
                   f"'{str(c)}', '{str(c)}', 0.000000000000, {o}, {round(uniform(2, 5), 0)}, 1, "
                   f"'2024-02-29 15:50:54', NULL)")

            m.execute(sql)


if __name__ == '__main__':
    pass
