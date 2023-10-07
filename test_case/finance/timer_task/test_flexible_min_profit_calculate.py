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
class TestFlexibleMinProfitCalculate:
    """
    每分钟活期收益计算
    FinanceFlexibleProfitJobHandler
    初始化一个活期项目，其他条件满足都充足
    A 用户存钱大于奖励额度
    B 用户存钱等于奖励额度
    C 用户存钱小于奖励额度
    D 用户已经赎回了
    E 活期产品下架，不生成记录
    :return:
    """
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

    @allure.story("每分钟活期收益计算 - 用户存钱大于奖励额度")
    def test_gt_award_quota(self):
        pass


if __name__ == '__main__':
    pytest.main([
        'test_v3_public_finance_product.py',
        '-s',
        '-W',
        'ignore:Module already imported:pytest.PytestWarning'
    ])
