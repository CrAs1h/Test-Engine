from random import choice

import allure

from model.superex_free_trade import SuperexFreeTrade
from utils.cache_process.cache_control import CacheHandler
from utils.context_function.time import TimeUtils
from utils.database.mysql_control import MysqlDB
from utils.requests_tools.request_control import HttpRequest


@allure.epic("自由区")
@allure.feature("自由区获取延期支付信息")
@allure.severity("blocker")
class TestMemoToPay:
    delay_day = None
    to_monday = None

    @classmethod
    def setup_class(cls):
        cls.db = MysqlDB()
        cls.url = '/free-spot-order/v3/memo/toPay'
        cls.user_id = CacheHandler.get_cache('user_id')
        # 延期天数
        cls.delay_day = 0
        cls.to_monday = TimeUtils().calculate_time(TimeUtils().last_monday(), days=8)
        cls.delay_day = int(SuperexFreeTrade.global_config(type=3)[0]['content'])
        cls.to_end_day = TimeUtils().calculate_time(cls.to_monday, days=cls.delay_day)

    @allure.story("下架时间内，查询信息")
    def test_memo_to_pay_in_time(self):
        memo_list = self.db.query(f"select * from superex_free_trade.memo "
                                  f"where status=1 and down_end_time>='{self.to_monday}' "
                                  f"and down_end_time<='{self.to_end_day}'")
        SuperexFreeTrade.memo_log(user_id=self.user_id, type=3, pay_time='is null', order_by='id desc')
        memo_id = choice([x['id'] for x in memo_list])
        if len(memo_list) == 0:
            raise ValueError('没有测试数据')

        result = HttpRequest.get(self.url + f"?memoId={choice(memo_list)}", client='app')
        assert result['msg'] == 'Query failed'

    @allure.story("不在下架时间，查询信息")
    def test_memo_to_pay_no_time(self):
        memo_list = SuperexFreeTrade.memo(user_id=self.user_id, status=1,
                                          down_end_time=f">'{TimeUtils.get_now_time()}'")
        memo_list = [x['id'] for x in memo_list]
        if len(memo_list) == 0:
            raise ValueError('没有测试数据')
        result = HttpRequest.get(self.url + f"?memoId={choice(memo_list)}", client='app')
        assert result['msg'] == 'Query failed'
