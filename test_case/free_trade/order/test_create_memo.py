from random import randint

import allure

from model.superex_free_trade import SuperexFreeTrade
from utils.cache_process.cache_control import CacheHandler
from utils.context_function.time import TimeUtils
from utils.requests_tools.request_control import HttpRequest
from .test_check_coin import TestCheckCoin
from ..free_trade_utils import FreeTradeUtils


@allure.epic("自由区")
@allure.feature("自由区")
@allure.severity("blocker")
class TestCreateMemo:

    @classmethod
    def setup_class(cls):
        cls.url = '/free-spot-order/v3/create-memo'
        cls.user_id = CacheHandler.get_cache('user_id')
        # 获取币种信息
        TestCheckCoin().test_choose_protocol()
        protocol, address, currency, currency_full, currency_digit, total_supply = TestCheckCoin().return_data
        cls.protocol = protocol
        create_memo_id = None

        # 如果是其他链，需要自己输入名称
        if protocol == 'SOL':
            currency = f'S{randint(0, 9)}LT{randint(0, 9)}OK{randint(0, 9)}'
            currency_full = currency + 'FULL'
        cls.base_param = {
            "protocol": protocol,
            "currencyAddress": address,
            "currency": currency,
            "currencyFull": currency_full.replace(' ', ''),
            "priceTick": str(randint(0, 10)),
            "currencyDigit": currency_digit,
            "blockchainQuery": "https://etherscan.io/tokens",
            "content": "enenenenen",
            "memo": currency + f'FB{randint(1, 9)}',
            # "totalIssueAmount": str(total_supply),
            "totalIssueAmount": str(1),
            "totalCirculation": str(1221),
            "imgs": "https://etherscan.io/token/images/mantle_32.png",
            "issueTime": "2022-01-01 12:12:12",
            "whitePaper": "https://www.baidu.com?wd=whitePaper",
            "officialWebsite": "https://www.baidu.com?wd=officialWebsite",
            # zh-TC,en,ja,ko,zhTC,ru,fa,uk,es,vi,fr
            "currencyInfoContentRequest": [
                {"language": "zh-TC",
                 "content": "A decentralized and open internet, created by the community using a technology designed by Telegram."},
            ]
        }

    @allure.story("正常创建交易对")
    def test_create_memo(self):
        # 发送创建请求
        result = HttpRequest.post(url=self.url, params=self.base_param, client='app')
        # 断言请求
        assert result['code'] == 200
        # 获取链的初始信息
        chain_info = FreeTradeUtils().get_chain(self.protocol)
        chain_trade = FreeTradeUtils().get_chain_trade_config(self.protocol)
        currency_result = SuperexFreeTrade.currency(
            user_id=self.user_id,
            currency=self.base_param['currency'],
            currency_full=self.base_param['currencyFull'],
            protocol=self.protocol,
            currency_address=self.base_param['currencyAddress'],
            inflow_min=chain_info['inflow_min'],
            outflow_min=chain_info['outflow_min'],
            outflow_max=chain_info['outflow_max'],
            outflow_automatic=chain_info['outflow_automatic'],
            outflow_fee=chain_info['outflow_fee'],
            inflow_confirm_number=chain_info['inflow_confirm_number'],
            outflow_confirm_number=chain_info['outflow_confirm_number'],
            gas_rate_limit=chain_info['gas_rate_limit'],
            inflow_type=chain_info['inflow_type'],
            outflow_type=chain_info['outflow_type'],
            inner_type=chain_info['inner_type'],
            _assert=True,
            _is_print=True
        )
        currency_id = currency_result[0]['id']
        SuperexFreeTrade.currency_trade_config(
            currency_id=currency_id,
            currency=self.base_param['currency'],
            # 科学计数法计算
            price_tick=str(1 * 10 ^ (-1 * int(self.base_param['priceTick']))),
            size_tick=str(chain_trade['size_tick']),
            buy_min=str(chain_trade['buy_min']),
            sell_min=str(chain_trade['sell_min']),
            sell_max=str(chain_trade['sell_max']),
            trade_min=str(chain_trade['trade_min']),
            trade_max=str(chain_trade['trade_max']),
            rise=str(chain_trade['rise']),
            fall=str(chain_trade['fall']),
            market_ratio_buy=str(chain_trade['market_ratio_buy']),
            market_ratio_sell=str(chain_trade['market_ratio_sell']),
            buy_fee_rate=str(chain_trade['buy_fee_rate']),
            sell_fee_rate=str(chain_trade['sell_fee_rate']),
            up_fee=str(chain_trade['up_fee']),
            down_fee=str(chain_trade['down_fee']),
            is_fee=chain_trade['is_fee'],
            status=1,
            _assert=True,
            _is_print=True
        )
        SuperexFreeTrade.currency_info(
            currency_id=currency_id,
            currency=self.base_param['currency'],
            protocol=self.protocol,
            currency_address=self.base_param['currencyAddress'],
            issue_time=str(self.base_param['issueTime']),
            total_issue_amount=str(self.base_param['totalIssueAmount']),
            total_circulation=str(self.base_param['totalCirculation']),
            currency_digit=str(self.base_param['currencyDigit']),
            blockchain_query=str(self.base_param['blockchainQuery']),
            white_paper=str(self.base_param['whitePaper']),
            official_website=str(self.base_param['officialWebsite']),
            status=1,
            memo_count=1,
            _assert=True,
            _is_print=True
        )
        # todo currency_info_content 人工断言

        # todo K线表创建
        end_day = int(SuperexFreeTrade.global_config(type=1)[0]['content'])
        # 断言memo 表
        start = TimeUtils.calculate_time(days=end_day,minutes=-5)
        end = TimeUtils.calculate_time(days=end_day, minutes=5)
        SuperexFreeTrade.memo(
            currency_id=currency_id,
            user_id=self.user_id,
            memo=self.base_param['memo'],
            currency=self.base_param['currency'],
            protocol=self.protocol,
            currency_address=self.base_param['currencyAddress'],
            status=1,
            down_count=0,
            protect_end_time=f"between '{start}' and '{end}'",
        )
