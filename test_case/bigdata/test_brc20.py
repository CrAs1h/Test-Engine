# _*_ coding: utf-8 _*_
# Time:     2023/12/20 10:18
# Author:   Otter.Lin
# Describe:
from decimal import Decimal, InvalidOperation, DivisionByZero

from requests import get
import allure

from model.superex_big_data import SuperexBigData
from model.superex_trade import SuperexTrade
from model.superex_make import SuperexMake
from utils.logging.log_decorator import INFO
from utils.context_function.calculate import round_
from utils.context_function.calculate import Calculate
from utils.database.redis import RedisUtils


@allure.epic("大数据")
@allure.feature("行情")
@allure.severity("critical")
class TestBrc20:
    r = RedisUtils()
    base_url = 'http://bigdata-trade.test.svc.cluster.local/v3/public/init/spotOrder/marketer?'
    start = '357214150035898369'
    end = '956953874518638594'

    def test_send_request(self):
        url = self.base_url + f'startTime=&endTime=&key=novaxUserCurrencyOrder&batch=&idStart={self.start}&idEnd={self.end}&page=&pageSize=&sort=&order='
        print(url)
        result = get(url=url).json()
        print(result)

    @allure.story("交易对统计")
    def test_transfer_statistics(self):
        # 获做市商创建时间
        # todo 是否要筛选状态
        merchant_list = SuperexMake.spot_maker()
        for merchant in merchant_list:
            merchant_user_id = merchant['user_id']
            symbol = merchant['symbol']

            # 获取当前统计数据
            # current_data = SuperexBigData.spot_marketer_statistics(user_id=merchant_user_id, symbol=symbol)
            current_data = []
            assert_data = self.transfer_data(current_data)

            spot_list = SuperexTrade.spot_order_record(
                user_id=merchant_user_id,
                symbol=symbol,
                id=f"BETWEEN {self.start} and {self.end}"
            )
            for spot in spot_list:
                if spot['trade_type'] == 1:
                    # 统计买入
                    assert_data['buy_count'] = assert_data['buy_count'] + Decimal('1')
                    # 交易
                    assert_data['buy_amount'] = assert_data['buy_amount'] + spot['trade_number']
                    assert_data['buy_turnover'] = assert_data['buy_turnover'] + spot['total']
                elif spot['trade_type'] == 2:
                    # 统计卖出
                    assert_data['sell_count'] = assert_data['sell_count'] + Decimal('1')
                    assert_data['sell_amount'] = assert_data['sell_amount'] + spot['trade_number']
                    assert_data['sell_turnover'] = assert_data['sell_turnover'] + spot['total']
                else:
                    raise ValueError('trade_type error')
            #  净持仓数量=买入数量-卖出数量
            assert_data['amount'] = assert_data['buy_amount'] - assert_data['sell_amount']
            # 净成交额=买入成交额-卖出成交额
            assert_data['turnover'] = assert_data['buy_turnover'] - assert_data['sell_turnover']
            # 持仓均价=（买入成交额-卖出成交额）/（买入数量-卖出数量）
            try:
                # assert_data['price'] = round_(assert_data['turnover'] / assert_data['amount'], 16, 2)
                assert_data['price'] = assert_data['turnover'] / assert_data['amount']
            except (InvalidOperation, DivisionByZero):
                assert_data['price'] = Decimal('0')

            statistics = SuperexBigData.spot_marketer_statistics(user_id=merchant_user_id, symbol=symbol)
            if assert_data['buy_count'] == 0 and assert_data['sell_count'] == 0:
                continue

            INFO.logger.warning(statistics)
            INFO.logger.warning(assert_data)
            INFO.logger.error(f"买笔数：{assert_data['buy_count']}       卖笔数：{assert_data['sell_count']}")
            INFO.logger.error(f"买笔数：{statistics[0]['buy_count']}       卖笔数：{statistics[0]['sell_count']}")
            INFO.logger.error(f"买数量：{assert_data['buy_amount']}       卖数量：{assert_data['sell_amount']}")
            INFO.logger.error(f"买数量：{statistics[0]['buy_amount']}       卖数量：{statistics[0]['sell_amount']}")
            INFO.logger.error(f"买成交额：{assert_data['buy_turnover']}       卖成交额：{assert_data['sell_turnover']}")
            INFO.logger.error(
                f"买成交额：{statistics[0]['buy_turnover']}       卖成交额：{statistics[0]['sell_turnover']}")
            assert assert_data['buy_turnover'] == statistics[0]['buy_turnover']
            assert assert_data['sell_turnover'] == statistics[0]['sell_turnover']
            INFO.logger.error(
                f"净持仓：{assert_data['amount']} 净成交：{assert_data['turnover']} 持仓均价：{assert_data['price']}")
            INFO.logger.error(
                f"净持仓：{statistics[0]['amount']} 净成交：{statistics[0]['turnover']} 持仓均价：{statistics[0]['price']}")
            coin = str(symbol).split('_')[0]

            INFO.logger.error(f"持仓均价:{statistics[0]['price']}")

            price = Calculate().change_usdt_amount(1, coin)

            INFO.logger.error(f"最新价:{price}")
            t = (price - assert_data['price']) * assert_data['amount']

            INFO.logger.error(f"盈亏参考:{t}")
            INFO.logger.error('')
            assert assert_data['amount'] == statistics[0]['amount']
            assert assert_data['turnover'] == statistics[0]['turnover']
            # assert assert_data['price'] == statistics[0]['price']

    @staticmethod
    def transfer_data(current_data):
        if len(current_data) == 0:
            assert_data = dict()
            assert_data['buy_count'] = Decimal('0')
            assert_data['sell_count'] = Decimal('0')
            assert_data['buy_amount'] = Decimal('0')
            assert_data['sell_amount'] = Decimal('0')
            assert_data['buy_turnover'] = Decimal('0')
            assert_data['sell_turnover'] = Decimal('0')
            # 下面两个不算
            assert_data['buy_price'] = Decimal('0')
            assert_data['sell_price'] = Decimal('0')
            assert_data['amount'] = Decimal('0')
            assert_data['turnover'] = Decimal('0')
            assert_data['price'] = Decimal('0')
            assert_data['profit'] = Decimal('0')
        elif len(current_data) == 1:
            assert_data = dict()
            assert_data['buy_count'] = current_data[0]['buy_count']
            assert_data['sell_count'] = current_data[0]['sell_count']
            assert_data['buy_amount'] = current_data[0]['buy_amount']
            assert_data['sell_amount'] = current_data[0]['sell_amount']
            assert_data['buy_turnover'] = current_data[0]['buy_turnover']
            assert_data['sell_turnover'] = current_data[0]['sell_turnover']
            assert_data['buy_price'] = current_data[0]['buy_price']
            assert_data['sell_price'] = current_data[0]['sell_price']
            assert_data['amount'] = current_data[0]['amount']
            assert_data['turnover'] = current_data[0]['turnover']
            assert_data['price'] = current_data[0]['price']
            assert_data['profit'] = current_data[0]['profit']
        else:
            raise ValueError('ERROR')
        return assert_data


if __name__ == '__main__':
    pass
