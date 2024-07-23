from decimal import Decimal
from random import choice, uniform, randint
from time import sleep

from model.superex_free_trade import SuperexFreeTrade
from utils.database.redis import RedisHandler
from utils.requests_tools.request_control import HttpRequest


class AutoTrade:
    headers = dict()
    init_temp = dict()

    def __init__(self):
        # todo 设置挂单用户
        # self.user_id = ['20221002', '20222008', '20221021']
        self.user_id = [ '20222008', '20221021']
        # todo 涨价幅度
        self.price_increase = -0.01
        # todo 设置挂单次数
        self.execute_number = 99999
        # todo 设置取价格次数
        self.get_price_num = 5
        self.sleep_time = 0.5

        self.currency_id = '86'
        self.memo_list = SuperexFreeTrade.memo(currency_id=self.currency_id)
        # 默认请求参数
        self.init_temp['currencyId'] = self.currency_id
        self.init_temp['orderPriceType'] = 1

        self.headers = dict()
        self.url = 'http://192.168.66.166:30289/v3/orders'

    def execute(self):
        new_price = eval(RedisHandler().get_hget(f'freeSpot:price', self.currency_id))['price']
        # 插入交易记录信息
        i = 0
        for _ in range(0, self.execute_number):
            # 设置多少次取一次价格
            i += 1
            if i > self.get_price_num:
                i = 0
                # todo 设置当前初始价
                new_price = eval(RedisHandler().get_hget(f'freeSpot:price', self.currency_id))['price']
            price = self.get_price(new_price)
            number = self.get_number()
            # 交易类型 1=买入 2=卖出
            AutoTrade.init_temp['tradeType'] = randint(1, 2)
            AutoTrade.init_temp['price'] = str(price)
            AutoTrade.init_temp['orderNumber'] = str(number)
            AutoTrade.init_temp['total'] = str(price * number)
            AutoTrade.init_temp['memoId'] = choice(self.memo_list)['id']

            self.headers['userId'] = choice(self.user_id)

            result = HttpRequest.post(url=self.url, params=self.init_temp, headers=self.headers)
            if result['msg'] == 'Order Successful':
                pass
            else:
                pass

            sleep(self.sleep_time)

    @staticmethod
    def get_number():
        if randint(0, 300) == 1:
            number = Decimal(str(randint(100, 1000)))
        else:
            number = Decimal(str(randint(2, 5)))
            x = randint(1, 4)
            if x == 1:
                number = Decimal(str(randint(1, 5)))
            elif x == 2:
                number = Decimal(str(randint(5, 8)))
            elif x == 3:
                number = Decimal(str(randint(8, 12)))
            else:
                number = Decimal(str(randint(12, 20)))
        return number

    def get_price(self, new_price):
        # 有 10%的概率会逆向操作
        AutoTrade.price_increase = uniform(-1, 1)
        if self.price_increase > 0:
            if randint(0, 10) >= 1:
                price = Decimal(str(round(uniform(new_price, float(new_price * (1 + self.price_increase))), 10)))
            else:
                price = Decimal(str(round(uniform(float(new_price * (1 - self.price_increase)), new_price), 10)))
        else:
            if randint(0, 10) >= 1:
                price = Decimal(str(round(uniform(float(new_price * (1 + self.price_increase)), new_price), 10)))
            else:
                price = Decimal(str(round(uniform(new_price, float(new_price * (1 - self.price_increase))), 10)))
        return price


if __name__ == '__main__':
    AutoTrade().execute()
