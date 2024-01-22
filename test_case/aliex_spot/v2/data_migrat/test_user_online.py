# _*_ coding: utf-8 _*_
# Time:     2024/1/22 11:58
# Author:   Otter.Lin
# Describe:
import allure

from model.superex_trade import SuperexTrade

from utils.context_function.calculate import round_
from utils.logging.log_decorator import INFO
from utils.database.impala import Impala
from utils.context_function.time import TimeUtils


@allure.epic("现货")
@allure.feature("每日资产备份")
@allure.severity("normal")
class TestAssetsDetailV2:
    # TODO 验证的 UID
    user_id = 20221021
    impala = Impala('ads')
    currency = SuperexTrade.currency()
    today = TimeUtils().get_now_time('D')
    yesterday = TimeUtils().calculate_time(time_format='D', days=-1)

    @allure.story('现货')
    def test_assets_detail_spot(self):
        data_list = SuperexTrade.spot_user_assets(user_id=self.user_id)

        for item in data_list:
            currency = item['currency']
            available = item['available']
            frozen = item['frozen']
            if available == 0 and frozen == 0:
                INFO.logger.warning('CONTINUE')
                continue
            _sql = (f"select * from ads_user_assets_detail where user_id={self.user_id} and currency='{currency}' "
                    f"and dt='{self.yesterday}' and type=1 and frozen={frozen} and available={available}")
            INFO.logger.info(f"CHECK: {_sql}")
            assert len(self.impala.query(_sql)) == 1
            INFO.logger.info('PASSED')
        # return

    def setup(self):
        INFO.logger.info('')
        INFO.logger.info('*' * 20 + 'start' + '*' * 20)

    def teardown(self):
        INFO.logger.info('*' * 20 + 'end' + '*' * 20)


if __name__ == '__main__':
    pass
