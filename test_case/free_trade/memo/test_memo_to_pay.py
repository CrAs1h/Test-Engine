from random import choice

import allure

from model.superex_free_trade import SuperexFreeTrade
from utils.cache_process.cache_control import CacheHandler
from utils.context_function.time import TimeUtils
from utils.database.mysql_control import MysqlDB
from utils.logging.log_decorator import INFO
from utils.requests_tools.request_control import HttpRequest


@allure.epic("自由区")
@allure.feature("自由区获取延期支付信息")
@allure.severity("blocker")
class TestMemoToPay:
    to_monday_d = None
    delay_day = None
    to_monday = None

    @classmethod
    def setup_class(cls):
        cls.db = MysqlDB()
        cls.url = '/free-spot-order/v3/memo/toPay'
        cls.user_id = CacheHandler.get_cache('user_id')
        # 延期天数
        cls.delay_day = 0
        cls.to_monday = TimeUtils().calculate_time(TimeUtils().last_monday(), days=7)
        cls.to_monday_d = TimeUtils().calculate_time(TimeUtils().last_monday(), days=7, time_type='datetime')
        cls.delay_day = int(SuperexFreeTrade.global_config(type=3)[0]['content'])
        cls.to_end_day = TimeUtils().calculate_time(cls.to_monday_d, days=cls.delay_day)

    @allure.story("下架时间内，查询信息")
    def test_memo_to_pay_in_time(self):
        memo_list = self.db.query(f"select * from superex_free_trade.memo as a "
                                  f"RIGHT JOIN `superex_free_trade`.memo_log as b on a.id=b.memo_id "
                                  f"where a.user_id='20221002' and a.`status`=1 and type='3' "
                                  f"and pay_time is null order by b.id desc")

        memo_info = choice([x for x in memo_list])
        currency_id = memo_info['currency_id']
        memo_id = memo_info['id']
        down_num = memo_info['down_count']

        down_fee = SuperexFreeTrade.currency_trade_config(currency_id=currency_id)[0]['down_fee']
        # 获取下架费用
        if len(memo_list) == 0:
            raise ValueError('没有测试数据')

        result = HttpRequest.get(self.url + f"?memoId={memo_id}", client='app')

        assert result['msg'] == 'success'
        # 预期下架费用
        if down_num == 0:
            assert_down_fee = down_fee
        else:
            assert_down_fee = down_fee * down_num
        # 下架时间
        down_time = TimeUtils.time_conversion(result['data']['shortTime'])
        trade_num = result['data']['downType1']
        trade_count = result['data']['downType2']
        pay_amount = result['data']['amount']
        payment_currency = result['data']['unit']
        INFO.logger.warning(f"预期下架费用：｛{assert_down_fee}｝")
        INFO.logger.warning(f"交易金额：{trade_num}   交易笔数：{trade_count}")
        INFO.logger.warning(f"下架时间：{down_time}   支付金额：{pay_amount}   支付币种：{payment_currency}")

    @allure.story("不在下架时间，查询信息")
    def test_memo_to_pay_no_time(self):
        memo_list = SuperexFreeTrade.memo(user_id=self.user_id, status=1,
                                          down_end_time=f">'{TimeUtils.get_now_time()}'")
        memo_list = [x['id'] for x in memo_list]
        if len(memo_list) == 0:
            raise ValueError('没有测试数据')
        result = HttpRequest.get(self.url + f"?memoId={choice(memo_list)}", client='app')
        assert result['msg'] == 'Query failed'
