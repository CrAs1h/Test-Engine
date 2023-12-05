# _*_ coding: utf-8 _*_
# Time:     2023/12/1 17:57
# Author:   Otter.Lin
# Describe:

import allure

from test_case.aliex_spot.account_utils import *


@allure.epic("现货")
@allure.feature("盈亏分析")
@allure.severity("critical")
class TestSpotCoinIncome:
    user_id = 20221021
    currency = 'xrp'
    before_amount = Decimal('0.0')
    current_price = Calculate().change_usdt_amount(1, str(currency))

    # @pytest.mark.skip
    @allure.story("单币种 - 累计盈亏")
    def test_spot_coin_earnings(self):
        current_number = SuperexTrade.spot_user_assets(user_id=self.user_id, currency=self.currency)[0]['available']
        _avg_price = avg_price(self.user_id, self.before_amount, self.currency)

        earnings = (self.current_price - _avg_price) * current_number
        INFO.logger.error(f'累计收益：{earnings}')

        ratio = (self.current_price - _avg_price) / _avg_price
        INFO.logger.error(f"累计收益率：{ratio * Decimal('100.00')} %")


if __name__ == '__main__':
    pass
