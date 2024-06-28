from decimal import Decimal
from time import sleep

import allure

from model.superex_free_trade import SuperexFreeTrade
from utils.context_function.calculate import round_
from utils.context_function.time import TimeUtils
from utils.database.mysql_control import MysqlDB
from utils.logging.log_decorator import INFO
from utils.requests_tools.request_control import HttpRequest


@allure.epic("自由区")
@allure.feature("分红统计")
@allure.severity("blocker")
class TestShare:
    db = MysqlDB()
    url = 'http://192.168.66.166:30289/v3/private/shareOrder/send'
    last_monday = None
    last_sunday = None
    share_profit_list = None

    @classmethod
    def setup_class(cls):
        TestShare.last_monday = TimeUtils().last_monday()
        TestShare.last_sunday = TimeUtils().calculate_time(cls.last_monday, days=7)
        TestShare.share_profit_list = SuperexFreeTrade.share_profit_config(order_by='seven_trade desc')

    @allure.story("分红计算器")
    def test_share(self):
        INFO.logger.info(f"上周一时间：｛{self.last_monday}｝，本周一时间：｛{self.last_sunday}｝")
        # 分组统计不同币的交易量
        currency_trade_group = self.db.query(
            f"select currency_id,sum(total) as s from superex_free_trade.spot_order_record "
            f"where status=1 and create_time>='{self.last_monday}' "
            f"and create_time <'{self.last_sunday}' group by currency_id"
        )

        # 分组统计不同币的卖出手续费
        currency_fee_group = self.db.query(
            f"select currency_id,sum(fee) as fee from superex_free_trade.spot_order_record "
            f"where status=1 and create_time>='{self.last_monday}' and trade_type=2 "
            f"and create_time <'{self.last_sunday}' group by currency_id"
        )

        # 将上面两个数据合并后转换成 dict
        currency_list = dict()
        for trade in currency_trade_group:
            for fee in currency_fee_group:
                if trade['currency_id'] == fee['currency_id']:
                    temp = dict()
                    temp['trade_sum'] = trade['s']
                    temp['trade_fee'] = fee['fee'] * -1
                    currency_list[trade['currency_id']] = temp
                    break

        # 统计各个副本的总交易量
        memo_group = self.db.query(
            f"select * from superex_free_trade.memo as a RIGHT JOIN (select memo_id,sum(total) as s,count(*)as c "
            f"from superex_free_trade.spot_order_record "
            f"where status=1 and create_time>='{self.last_monday}' and create_time <'{self.last_sunday}' "
            f"group by memo_id) as b on a.id=b.memo_id "
            f"where status=1"
        )
        # 计算副本的交易量占比，得出分红结果
        memo_list = dict()
        for memo in memo_group:
            memo_id = memo['memo_id']
            currency_id = memo['currency_id']
            memo_trade = memo['s']
            temp = dict()
            # 计算占比
            total_percent = memo_trade / currency_list[currency_id]['trade_sum']
            fee_percen = total_percent * currency_list[currency_id]['trade_fee']

            # 计算分红阶梯
            p = Decimal('0')
            for item in self.share_profit_list:
                if memo_trade > item['seven_trade']:
                    p = item['ratio'] / 100
                    break
            # 哪怕没有分红也要有统计数据
            # if p == 0 or fee_percen * p < 0.01:
            #     continue

            temp['memo_trade'] = str(memo_trade)
            temp['memo_count'] = str(memo['c'])
            temp['currency_sum'] = str(currency_list[currency_id]['trade_sum'])
            temp['currency_fee'] = str(currency_list[currency_id]['trade_fee'])
            temp['fee_percen'] = str(fee_percen)
            temp['total_percent'] = str(total_percent)
            temp['profit_percent'] = str(p)
            temp['share'] = str(fee_percen * p)
            temp['memo'] = memo['memo']
            temp['currency'] = memo['currency']
            temp['protocol'] = memo['protocol']
            temp['currency_address'] = memo['currency_address']
            temp['user_id'] = memo['user_id']

            memo_list[memo_id] = temp
        # 请求接口
        HttpRequest.get(self.url)
        # 等待接口创建
        sleep(6)
        INFO.logger.info(memo_list)

        today_time = TimeUtils().get_now_time('D', 'datetime')
        today_time = '2024-06-24 00:00:00'
        result_data = self.db.query(f"select * from superex_free_trade.memo_week_statistics "
                                    f"where create_time='{today_time}'")
        if len(result_data) == 0:
            if len(memo_list) != 0:
                raise ValueError('没有查询到结果')
        else:
            assert len(result_data) == len(memo_list)
        for data in result_data:
            memo_id = data['memo_id']

            INFO.logger.warning(f'正在断言：【{memo_id}】')
            INFO.logger.warning(f'对手：【{data}】')
            INFO.logger.warning(f'我方：{memo_list[memo_id]}')
            # 每周统计表断言
            assert round_(Decimal(data['trade_amount']), 7, 2) == round_(Decimal(memo_list[memo_id]['memo_trade']), 7,
                                                                         2)
            assert round_(Decimal(data['trade_count']), 2, 2) == round_(Decimal(memo_list[memo_id]['memo_count']), 2, 2)
            assert round_(Decimal(data['all_total']), 7, 2) == round_(Decimal(memo_list[memo_id]['currency_sum']), 7, 2)
            assert round_(Decimal(data['all_usdt_fee']), 7, 2) == round_(Decimal(memo_list[memo_id]['currency_fee']), 7,
                                                                         2)
            assert round_(Decimal(data['total_percent']), 6, 2) == round_(Decimal(memo_list[memo_id]['total_percent']),
                                                                          6, 2)
            assert round_(Decimal(data['fee_percent']), 7, 2) == round_(Decimal(memo_list[memo_id]['fee_percen']), 7, 2)
            assert round_(Decimal(data['profit_percent']), 2, 2) == round_(
                Decimal(memo_list[memo_id]['profit_percent']), 2, 2)
            assert round_(Decimal(data['profit']), 2, 2) == round_(Decimal(memo_list[memo_id]['share']), 2, 2)

            # 分红表的断言
            result = SuperexFreeTrade.share_profit_order(
                user_id=memo_list[memo_id]['user_id'],
                memo=memo_list[memo_id]['memo'],
                currency=memo_list[memo_id]['currency'],
                protocol=memo_list[memo_id]['protocol'],
                currency_address=memo_list[memo_id]['currency_address'],
                status=1,
                share_amount=str(round_(Decimal(memo_list[memo_id]['share']), 2, 2)),
            )
            if Decimal(memo_list[memo_id]['share']) < Decimal('0.01'):
                assert len(result) == 0
            else:
                assert len(result) > 0
            INFO.logger.warning('')
