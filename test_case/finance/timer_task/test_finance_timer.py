# _*_ coding: utf-8 _*_
# Time:     2023/9/22 16:25
# Author:   Otter.Lin
# Describe:
from decimal import Decimal

import allure
import pytest

from utils.database.redis_control import RedisHandler
from utils.database.model.finance_init_project import InitProject
from utils.database.model.finance import ModelFinance, ModelMongoFinance
from utils.requests_tools.xxl_job_request import XXLJobRequest


@allure.epic("理財")
@allure.feature("定时任务")
@allure.severity("blocker")
class TestFinanceTimer:
    init_project = InitProject()
    mf = ModelFinance()
    r = RedisHandler()
    xxl = XXLJobRequest()

    @classmethod
    def setup_class(cls):
        cls.init_project.run_init()
        # 初始化后得到的项目 id
        cls.product_id = cls.init_project.product_id

    def setup_method(self):
        pass

    @allure.story("每分钟活期年化率任务")
    def test_min_flexible_year_percent(self):
        """
        FinanceFlexibleAprJobHandler
        # 依赖 assert_apr.py 这个结果
        # todo 应该用 min_log 当天的平均值
        :return:
        """
        redis = RedisHandler()
        result = self.mf.get_award_apr()

        db_base_apr = result['base_apr']
        db_award_apr = result['award_apr']
        r_base_apr = Decimal(str(redis.get_key('finance:minuteBaseApr')))
        r_award_apr = Decimal(str(redis.get_key('finance:minuteAwardApr')))
        # 校验数据库和REDIS值是否相等
        assert '{:.8f}'.format(db_award_apr) == '{:.8f}'.format(r_award_apr)
        assert '{:.8f}'.format(db_base_apr) == '{:.8f}'.format(r_base_apr)

    def teardown_method(self):
        pass

    @classmethod
    def teardown_class(cls):
        cls.mf.delete_product(cls.init_project.product_id)


if __name__ == '__main__':
    pytest.main([
        'test_v3_public_finance_product.py',
        '-s',
        '-W',
        'ignore:Module already imported:pytest.PytestWarning'
    ])
