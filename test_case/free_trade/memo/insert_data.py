# _*_ coding: utf-8 _*_
# Time:     2024/6/24 14:15
# Author:   Otter.Lin
# Describe:
from decimal import Decimal
from random import choice, uniform, randint

from model.superex_free_trade import SuperexFreeTrade
from utils.context_function.context import Context
from utils.context_function.time import TimeUtils
from utils.database.mysql_control import MysqlDB
from utils.logging.log_decorator import INFO


class InsertData:

    def __init__(self):
        # todo 设置MEMO创建者的用户id
        self.user_id = 20221002
        # 插入条数
        self.insert_num = 5
        # 手续费设置
        self.buy_fee = Decimal('0')
        self.sell_fee = Decimal('0')
        self.db = MysqlDB()
        self.last_monday = TimeUtils().last_monday()
        self.random_time = TimeUtils().calculate_time(self.last_monday, days=randint(0, 6), hours=randint(0, 24),
                                                      minutes=randint(0, 60), seconds=randint(0, 60))
        self.memo_list = self.db.query(f"select * from superex_free_trade.memo where user_id={self.user_id}")

    def execute(self):
        for item in self.memo_list:
            print(f"MEMO_ID:[{item['id']}]\tcurrency_id:[{item['currency_id']}]\t"
                  f"user_id:[{item['user_id']}]\tmemo:[{item['memo']}]\t\t\tcurrency:[{item['currency']}]")
        # 手动输入ID
        memo_id = int(input(f"请输入添加数据的memoID，一次性添加{self.insert_num}条"))
        # 获取memo信息
        memo_info = SuperexFreeTrade.memo(id=memo_id)[0]

        protocol = memo_info['protocol']
        memo = memo_info['memo']
        currency = memo_info['currency']
        currency_id = memo_info['currency_id']
        currency_address = memo_info['currency_address']

        # 查找是否有 相同 MEMO
        result = SuperexFreeTrade.memo(currency_id=currency_id, id=f'<>{memo_id}')
        same_flag = False
        same_info = None
        if len(result) != 0:
            INFO.logger.warning('有相同MEMO的数据')
            same_flag = True
            same_info = choice(result)
            INFO.logger.info(same_info)
        else:
            INFO.logger.error('没相同MEMO的数据')

        # 插入交易记录信息
        for _ in range(0, self.insert_num):
            price = round(uniform(0, 5), 4)
            trade_num = round(uniform(1, 10), 2)
            total = Decimal(str(price)) * Decimal(str(trade_num))
            order_id_1 = Context().get_random_order_no(5)
            order_id_2 = Context().get_random_order_no(5)
            if same_flag:
                # 增加对象的数据
                self.insert(order_id_1, order_id_2, currency, protocol, currency_address, currency_id,
                            memo_id, memo, price, trade_num, 'USDT',
                            total, 1, Decimal(str(trade_num)) * self.buy_fee, currency,
                            Decimal(str(trade_num)) * self.buy_fee * Decimal(str(price)),
                            2, self.random_time)

                self.insert(order_id_2, order_id_1, currency, protocol, currency_address, currency_id,
                            same_info['id'], same_info['memo'], price, trade_num, 'USDT',
                            total, 2, total * self.sell_fee, 'USDT', total * self.sell_fee,
                            1, self.random_time)
            else:
                # 两条都是自己的数据
                self.insert(order_id_1, order_id_2, currency, protocol, currency_address, currency_id,
                            memo_id, memo, price, trade_num, 'USDT',
                            total, 1, Decimal(str(trade_num)) * self.buy_fee, currency,
                            Decimal(str(trade_num)) * self.buy_fee * Decimal(str(price)),
                            2, self.random_time)

                self.insert(order_id_2, order_id_1, currency, protocol, currency_address, currency_id,
                            memo_id, memo, price, trade_num, 'USDT',
                            total, 2, total * self.sell_fee, 'USDT', total * self.sell_fee,
                            1, self.random_time)

    def insert(self, id1, id2, currency, protocol, currency_address, currency_id, memo_id, memo, price, trade_number,
               total_currency, total, trade_type, fee, fee_currency, fee_usdt, role, create_time):
        t= TimeUtils().calculate_time(self.last_monday, days=randint(0, 6), hours=randint(0, 24),
                                   minutes=randint(0, 60), seconds=randint(0, 60))
        self.db.execute(f"INSERT INTO `superex_free_trade`.`spot_order_record` (`id`, `user_id`, `order_id`, "
                        f"`order_opposite_id`, `currency`, `protocol`, `currency_address`, `currency_id`, "
                        f"`memo_id`, `memo`, `price`, `trade_number`, `total_currency`, `total`, `trade_type`,"
                        f" `fee`, `fee_currency`, `fee_usdt`, `role`, `status`, `create_time`) "
                        f"VALUES ({Context().get_random_order_no(5)}, {self.user_id},"
                        f" {id1}, {id2}, "
                        f"'{currency}', '{protocol}', '{currency_address}', {currency_id}, {memo_id}, '{memo}',"
                        f" '{price}', '{trade_number}', '{total_currency}', '{total}',"
                        f" {trade_type},'{fee}', '{fee_currency}', '{fee_usdt}', {role}, 1, '{t}')")


if __name__ == '__main__':
    InsertData().execute()
