# _*_ coding: utf-8 _*_
# Time:     2023/11/30 17:02
# Author:   Otter.Lin
# Describe:
from time import sleep

import allure

from utils.context_function.time import TimeUtils
from test_case.aliex_spot.account_utils import *
from utils.database.redshift import RedShift


@allure.epic("现货")
@allure.feature("每日资产备份")
@allure.severity("normal")
class TestAssetsDetail:
    r = RedShift()
    base_url = 'http://192.168.10.223:51102'
    user_id = 20221021
    sleep_time = 8
    time = TimeUtils().get_current_datetime('D')

    def setup(self):
        INFO.logger.error('请求时间：' + self.time)

    @allure.story('现货')
    def test_assets_detail_spot(self):
        request_result = get(url=self.base_url + f'/v3/private/assets/init/spot/user/everyday?time={self.time}').json()
        INFO.logger.info(request_result)
        sleep(self.sleep_time)
        # 现货
        spot_list = get_spot_amount(self.user_id, is_account=False)
        for key, value in spot_list.items():
            result = self.r.query(
                f"select * from warehouse.assets_detail where user_id={self.user_id} and currency='{key}' "
                f"and operation=1 and create_time_key='{self.time}' "
                f"order by create_time desc "
            )
            INFO.logger.warning(f'[1]当前断言币种:{key}')
            INFO.logger.error(f"预期数据:{value['amount']}  ***  {value['usdt']}  ***  {value['btc']}")
            if result:
                INFO.logger.error(
                    f"断言数据:{result[0]['amount']}  ***  {result[0]['usdt_price']}  ***  {result[0]['btc_amount']}")
            else:
                INFO.logger.error(f"未发现断言数据")
            INFO.logger.info('************************************')

    @allure.story('合约')
    def test_assets_detail_swap(self):
        INFO.logger.error('请求时间：' + self.time)
        result = get(url=self.base_url + f'/v3/private/assets/init/swap/user/everyday?time={self.time}').json()
        INFO.logger.info(result)
        sleep(self.sleep_time)
        # 合约
        swap_list = get_swap_amount(self.user_id, is_account=False)
        for key, value in swap_list.items():
            result = self.r.query(
                f"select currency,sum(usdt_price) as usdt_price,sum(btc_amount) as btc_amount,sum(amount) as amount "
                f"from warehouse.assets_detail where user_id={self.user_id} and currency='{key}' "
                f"and operation=2 and create_time_key='{self.time}' group by currency")
            INFO.logger.warning(f'[2]当前断言币种:{key}')
            INFO.logger.error(f"预期数据:{value['amount']}  ***  {value['usdt']}  ***  {value['btc']}")
            if result:
                INFO.logger.error(
                    f"断言数据:{result[0]['amount']}  ***  {result[0]['usdt_price']}  ***  {result[0]['btc_amount']}")
            else:
                INFO.logger.error(f"未发现断言数据")
            INFO.logger.info('************************************')

    @allure.story('合约盈亏')
    def test_assets_detail_swap_er(self):
        result = get(url=self.base_url + f'/v3/private/assets/init/swap/position/everyday?time={self.time}').json()
        INFO.logger.info(result)
        sleep(self.sleep_time)
        # 合约未实现盈亏
        swap_earnings_list = get_swap_position_amount_db(self.user_id)
        for key, value in swap_earnings_list.items():
            result = self.r.query(
                f"select  currency,sum(usdt_price) as usdt_price,sum(btc_amount) as btc_amount,sum(amount) as amount "
                f" from warehouse.assets_detail where user_id={self.user_id} and currency='{key}' and operation=3 "
                f"and create_time_key='{self.time}'  group by currency")
            INFO.logger.warning(f'[3]当前断言币种:{key}')
            INFO.logger.error(f"预期数据:{value['amount']}  ***  {value['usdt']}  ***  {value['btc']}")
            if result:
                INFO.logger.error(
                    f"断言数据:{result[0]['amount']}  ***  {result[0]['usdt_price']}  ***  {result[0]['btc_amount']}")
            else:
                INFO.logger.error(f"未发现断言数据")
            INFO.logger.info('************************************')

    @allure.story('P2P')
    def test_assets_detail_p2p(self):
        result = get(url=self.base_url + f'/v3/private/assets/init/otc/user/everyday?time={self.time}').json()
        INFO.logger.info(result)
        sleep(self.sleep_time)
        # P2P资产
        p2p_list = get_p2p_amount(self.user_id, is_account=False)
        for key, value in p2p_list.items():
            result = self.r.query(
                f"select currency,sum(usdt_price) as usdt_price,sum(btc_amount) as btc_amount,sum(amount) as amount  "
                f"from warehouse.assets_detail where user_id={self.user_id} and currency='{key}' "
                f"and create_time_key='{self.time}' and operation=4 group by currency")
            INFO.logger.warning(f'[4]当前断言币种:{key}')
            INFO.logger.error(f"预期数据:{value['amount']}  ***  {value['usdt']}  ***  {value['btc']}")
            if result:
                INFO.logger.error(
                    f"断言数据:{result[0]['amount']}  ***  {result[0]['usdt_price']}  ***  {result[0]['btc_amount']}")
            else:
                INFO.logger.error(f"未发现断言数据")
            INFO.logger.info('************************************')

    @allure.story('理财利息')
    def test_assets_detail_finance_account(self):
        result = get(url=self.base_url + f'/v3/private/assets/init/finance/account/everyday?time={self.time}').json()
        INFO.logger.info(result)
        sleep(self.sleep_time)
        # 理财-利息资产
        finance_interest_list = get_finance_amount(self.user_id, is_account=False)
        for key, value in finance_interest_list.items():
            result = self.r.query(
                f"select currency,sum(usdt_price) as usdt_price,sum(btc_amount) as btc_amount,sum(amount) as amount  "
                f"from warehouse.assets_detail where user_id={self.user_id} and currency='{key}' "
                f"and create_time_key='{self.time}' "
                f"and operation=5 group by currency")
            INFO.logger.warning(f'[5]当前断言币种:{key}')
            INFO.logger.error(f"预期数据:{value['amount']}  ***  {value['usdt']}  ***  {value['btc']}")
            if result:
                INFO.logger.error(
                    f"断言数据:{result[0]['amount']}  ***  {result[0]['usdt_price']}  ***  {result[0]['btc_amount']}")
            else:
                INFO.logger.error(f"未发现断言数据")
            INFO.logger.info('************************************')

    @allure.story('理财持仓')
    def test_assets_detail_finance_deposit(self):
        result = get(
            url=self.base_url + f'/v3/private/assets/init/finance/deposit/everyday?time={self.time}').json()
        INFO.logger.info(result)
        sleep(self.sleep_time)
        # 理财-持仓资产
        finance_deposit_list = get_finance_deposit_amount(self.user_id, is_account=False)
        for key, value in finance_deposit_list.items():
            result = self.r.query(
                f"select currency,sum(usdt_price) as usdt_price,sum(btc_amount) as btc_amount,sum(amount) as amount  "
                f"from warehouse.assets_detail where user_id={self.user_id} and currency='{key}'"
                f" and create_time_key='{self.time}'  and operation=6 group by currency")
            INFO.logger.warning(f'[6]当前断言币种:{key}')
            INFO.logger.error(f"预期数据:{value['amount']}  ***  {value['usdt']}  ***  {value['btc']}")
            if result:
                INFO.logger.error(
                    f"断言数据:{result[0]['amount']}  ***  {result[0]['usdt_price']}  ***  {result[0]['btc_amount']}")
            else:
                INFO.logger.error(f"未发现断言数据")
            INFO.logger.info('************************************')

    @allure.story('ET')
    def test_assets_detail_et(self):
        result = get(
            url=self.base_url + f'/v3/private/assets/init/activity/everyday?time={self.time}').json()
        INFO.logger.info(result)
        sleep(self.sleep_time)
        # ET奖励资产 涵活动赠送的SCS
        et_rewards_list = get_et_rewards_amount(self.user_id, is_account=False)
        for key, value in et_rewards_list.items():
            result = self.r.query(
                f"select currency,sum(usdt_price) as usdt_price,sum(btc_amount) as btc_amount,sum(amount) as amount  "
                f"from warehouse.assets_detail where user_id={self.user_id} and currency='{key}' "
                f"and create_time_key='{self.time}'  and operation=7 group by currency")
            INFO.logger.warning(f'[7]当前断言币种:{key}')
            INFO.logger.error(f"预期数据:{value['amount']}  ***  {value['usdt']}  ***  {value['btc']}")
            if result:
                INFO.logger.error(
                    f"断言数据:{result[0]['amount']}  ***  {result[0]['usdt_price']}  ***  {result[0]['btc_amount']}")
            else:
                INFO.logger.error(f"未发现断言数据")
            INFO.logger.info('************************************')

    @allure.story('scs')
    def test_assets_detail_scs(self):
        result = get(
            url=self.base_url + f'/v3/private/assets/init/scs/everyday?time={self.time}').json()
        INFO.logger.info(result)
        sleep(self.sleep_time)
        # Scs奖励资产
        scs_list = get_scs_amount(self.user_id, is_account=False)
        for key, value in scs_list.items():
            result = self.r.query(
                f"select currency,sum(usdt_price) as usdt_price,sum(btc_amount) as btc_amount,sum(amount) as amount  "
                f"from warehouse.assets_detail where user_id={self.user_id} and currency='{key}' "
                f"and create_time_key='{self.time}'  and operation=8 group by currency")
            INFO.logger.warning(f'[8]当前断言币种:{key}')
            INFO.logger.error(f"预期数据:{value['amount']}  ***  {value['usdt']}  ***  {value['btc']}")
            if result:
                INFO.logger.error(
                    f"断言数据:{result[0]['amount']}  ***  {result[0]['usdt_price']}  ***  {result[0]['btc_amount']}")
            else:
                INFO.logger.error(f"未发现断言数据")
            INFO.logger.info('************************************')


if __name__ == '__main__':
    pass
