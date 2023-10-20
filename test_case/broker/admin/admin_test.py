# _*_ coding: utf-8 _*_
# Time:     2023/10/20 11:27
# Author:   Otter.Lin
# Describe:
from decimal import Decimal
from utils.database.redis_control import RedisHandler
from utils.logging.log_decorator import INFO


class AdminTest:
    r = RedisHandler()

    def calculator(self, data_list, data_key, currency_key):
        sum = Decimal('0.0')
        for data in data_list:
            amount = data[data_key]
            if data[currency_key] != 'usdt':
                # 去 redis 拿当前现价
                coin_price = eval(self.r.get_hget('spot:new:price', data[currency_key] + '_usdt'))['price']
                sum += data[data_key] * Decimal(str(coin_price))
            sum += amount
        INFO.logger.info(f'总额：{sum}')


if __name__ == '__main__':
    from utils.database.model.spot import ModelSpot
    from utils.database.model.trade import ModelTrade

    ms = ModelSpot()
    mt = ModelTrade()
    t = AdminTest()
    t.calculator(mt.get_spot_order_record(20221044, 334337135653945344), 'fee', 'fee_currency')
