import allure
import pytest

from model.superex_free_trade import SuperexFreeTrade
from utils.context_function.time import TimeUtils
from utils.database.mysql_control import MysqlDB
from utils.logging.log_decorator import INFO
from utils.requests_tools.request_control import HttpRequest


@allure.epic("自由区")
@allure.feature("副本退市下架条件检查定时任务调度-每周一次")
@allure.severity("blocker")
class TestMemoDownCheck:
    db = MysqlDB()
    url = 'http://192.168.66.166:30289/v3/private/memo/down/time'

    last_monday = ''
    last_sunday = ''
    # 门槛
    need_trade_total = 0
    need_trade_count = 0
    # 延期天数
    delay_day = 0

    @classmethod
    def setup_class(cls):
        # 检查需要下架的副本
        TestMemoDownCheck.last_monday = TimeUtils().last_monday()
        TestMemoDownCheck.last_sunday = TimeUtils().calculate_time(cls.last_monday, days=7)
        TestMemoDownCheck.need_trade_total = SuperexFreeTrade.down_config(down_type=1)[0]['seven_trade']
        TestMemoDownCheck.need_trade_count = SuperexFreeTrade.down_config(down_type=2)[0]['seven_trade']
        TestMemoDownCheck.delay_day = int(SuperexFreeTrade.global_config(type=3)[0]['content'])
        INFO.logger.warning(f"当前交易金额门槛：｛{cls.need_trade_total}｝，交易笔数门槛｛{cls.need_trade_count}｝")

    @pytest.mark.run(order=2)
    @allure.story("副本下架定时")
    def test_memo_down_check(self):
        # '是否已下架:0=禁用,1=启用',
        # 在上周到期的副本，已过新手保护期，状态为上架
        memo_list = self.db.query(f"select * from superex_free_trade.memo where down_end_time>='{self.last_monday}' "
                                  f"and down_end_time < '{self.last_sunday}' and status=1 "
                                  f"and protect_end_time <='{TimeUtils.get_now_time()}'")
        # memo_list = SuperexFreeTrade.memo(
        #     down_end_time=f"between '{self.last_monday}' and '{self.last_sunday}'",
        #     protect_end_time=f"<='{TimeUtils.get_now_time()}'",
        #     status='1'
        # )
        if len(memo_list) == 0:
            INFO.logger.error('没有需要下架的副本')
        for item in memo_list:
            INFO.logger.warning(f"副本【{item['memo']}】需要下架")
            memo_id = item['id']
            memo = item['memo']
            # 已下架次数
            down_count = item['down_count']
            protocol = item['protocol']
            chain_id = SuperexFreeTrade.chain(protocol=protocol)[0]['id']
            user_id = item['user_id']
            currency = item['currency']
            currency_id = item['currency_id']
            currency_address = item['currency_address']

            down_fee = SuperexFreeTrade.currency_trade_config(currency_id=currency_id)[0]['down_fee']

            # 下架延期手续费
            down_fee = SuperexFreeTrade.chain_trade_config(chain_id=chain_id)[0]['down_fee']
            result = self.db.query(f"select ifnull(SUM(total),0) as total, ifnull(count(*),0) as countTrade "
                                   f"from superex_free_trade.spot_order_record "
                                   f"where create_time >= '{self.last_monday}' and create_time < '{self.last_sunday}' "
                                   f"and memo_id='{memo_id}'")
            trade_total = result[0]['total']
            trade_count = result[0]['countTrade']
            INFO.logger.warning(
                f"副本名称：【{item['memo']}】，ID：【{memo_id}】，成交额度：【{str(trade_total)}】，成交笔数：【{trade_count}】")

            if trade_count < self.need_trade_count and trade_total < self.need_trade_total:
                INFO.logger.error('当前副本不满足门槛，需要触发下架')
                INFO.logger.warning(f"预期下架费用：｛{(down_count + 1) * down_fee}｝")
            else:
                INFO.logger.info('当前副本满足门槛，无需下架')
            INFO.logger.info('')
        # 请求下架定时任务
        HttpRequest.get(self.url)
