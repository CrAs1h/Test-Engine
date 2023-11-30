# _*_ coding: utf-8 _*_
# Time:     2023/11/30 17:02
# Author:   Otter.Lin
# Describe:
from decimal import Decimal

import allure
import pytest

from model.superex_trade import SuperexTrade
from utils.logging.log_decorator import INFO
from utils.database.redis_control import RedisUtils


@allure.epic("现货")
@allure.feature("每日资产10分钟趋势")
@allure.severity("normal")
class TestSpotAsset:

    @allure.story("现货资产快照")
    def test_spot_backups(self):
        user_id = 20221043
        # 获取现货当前资产
        spot_account_list = SuperexTrade().spot_user_assets(user_id=user_id)

        # 现货折算
        usdt_amount = Decimal('0.0')
        btc_amount = Decimal('0.0')
        for account in spot_account_list:
            currency = account['currency']
            available = account['available']
            frozen = account['frozen']
            total = available + frozen
            # USDT 价格
            if currency != 'usdt':
                usdt_amount += total * Decimal(str(RedisUtils().get_usdt_price(currency + '_usdt')))
            else:
                usdt_amount += total
            # BTC 价格
            if currency not in ['btc', 'usdt']:
                btc_price = Decimal(str(RedisUtils().get_usdt_price(currency + '_btc')))
                if btc_price == 0:
                    change_amount = total * Decimal(str(RedisUtils().get_usdt_price(currency + '_usdt')))
                btc_amount += total * Decimal(str(RedisUtils().get_usdt_price(currency + '_btc')))
            elif currency == 'btc':
                btc_amount += total
            elif currency == 'usdt':
                btc_amount += total / Decimal(str(RedisUtils().get_usdt_price(currency + 'btc_usdt')))
            else:
                raise ValueError('error')
        INFO.logger.info(f'现货USDT总额：{usdt_amount}')
        INFO.logger.info(f'现货BTC总额：{btc_amount}')


if __name__ == '__main__':
    pass
