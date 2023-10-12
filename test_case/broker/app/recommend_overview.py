# _*_ coding: utf-8 _*_
# Time:     2023/10/11 10:00
# Author:   Otter.Lin
# Describe:
from decimal import Decimal

import allure
import pytest

from utils.database.redis_control import RedisHandler
from utils.database.model.broker import ModelBroker
from utils.logging.log_decorator import INFO


@allure.epic("APP")
@allure.feature("推荐概览")
@allure.severity("blocker")
class TestRecommendOverview:
    r = RedisHandler()
    mb = ModelBroker()
    coin_price_list = None
    # 设置上级用户 ID
    user_id = 1001

    @allure.story("用户累计收益")
    def test_user_total(self):
        """
        # TODO 没有写断言，只是测试工具
        :return:
        """
        normal_up_spot = self.calculator(self.mb.get_normal_user_assets(self.user_id, 1, 1))
        normal_up_swap = self.calculator(self.mb.get_normal_user_assets(self.user_id, 1, 2))
        normal_down_spot = self.calculator(self.mb.get_normal_user_assets(self.user_id, 2, 1))
        normal_down_swap = self.calculator(self.mb.get_normal_user_assets(self.user_id, 2, 2))
        broker_up_spot = self.calculator(self.mb.get_user_assets(self.user_id, 1, 1))
        broker_up_swap = self.calculator(self.mb.get_user_assets(self.user_id, 1, 2))
        broker_down_spot = self.calculator(self.mb.get_user_assets(self.user_id, 2, 1))
        broker_down_swap = self.calculator(self.mb.get_user_assets(self.user_id, 2, 2))
        _sum = (normal_up_swap + normal_up_spot + normal_down_swap + normal_down_spot +
                broker_down_swap + broker_down_spot + broker_up_swap + broker_up_spot)
        INFO.logger.info(_sum)

    def calculator(self, data_list):
        """
        折 U 方法
        :param data_list:
        :return:
        """
        _sum = 0
        for data in data_list:
            total = data['total']
            if data['currency'] != 'usdt':
                # 去 redis 拿当前现价
                coin_price = eval(self.r.get_hget('spot:new:price', data['currency'] + '_usdt'))['price']
                total = data['total'] * Decimal(str(coin_price))
            _sum += total
        return _sum

    @allure.story("推荐概览 - 推荐 - 概览")
    def test_recommend_overview(self):
        """
        :return: overview_list
        """
        overview_list = list()
        user_list = self.mb.get_user_invitation_record(self.user_id)
        for user in user_list:
            t = dict()
            t['user_id'] = user['invitee_id']
            t['create_time'] = user['create_time']
            # 计算两个资产的现价
            normal = self.calculator(self.mb.get_normal_user_assets(user['invitee_id'], 2))
            broker = self.calculator(self.mb.get_user_assets(user['invitee_id'], 2))
            t['total'] = normal + broker
            overview_list.append(t)
        # 按照时间降序
        sorted_list = sorted(overview_list, key=lambda x: x['create_time'], reverse=True)
        for item in sorted_list:
            INFO.logger.warning(item)

    @allure.story("推荐概览 - 推荐 - 合约")
    def test_recommend_swap(self):
        """
        :return: overview_list
        """
        overview_list = list()
        user_list = self.mb.get_user_invitation_record(self.user_id)
        for user in user_list:
            t = dict()
            t['user_id'] = user['invitee_id']
            t['create_time'] = user['create_time']
            # 计算两个资产的现价
            normal = self.calculator(self.mb.get_normal_user_assets(user['invitee_id'], 2, 1))
            broker = self.calculator(self.mb.get_user_assets(user['invitee_id'], 2, 1))
            t['total'] = normal + broker
            overview_list.append(t)
        # 按照时间降序
        sorted_list = sorted(overview_list, key=lambda x: x['create_time'], reverse=True)
        for item in sorted_list:
            INFO.logger.warning(item)

    @allure.story("推荐概览 - 推荐 - 现货")
    def test_recommend_spot(self):
        """
        :return: overview_list
        """
        overview_list = list()
        user_list = self.mb.get_user_invitation_record(self.user_id)
        for user in user_list:
            t = dict()
            t['user_id'] = user['invitee_id']
            t['create_time'] = user['create_time']
            # 计算两个资产的现价
            normal = self.calculator(self.mb.get_normal_user_assets(user['invitee_id'], 2, 2))
            broker = self.calculator(self.mb.get_user_assets(user['invitee_id'], 2, 2))
            t['total'] = normal + broker
            overview_list.append(t)
        # 按照时间降序
        sorted_list = sorted(overview_list, key=lambda x: x['create_time'], reverse=True)
        for item in sorted_list:
            INFO.logger.warning(item)


if __name__ == '__main__':
    pytest.main([
        'test_v3_public_finance_product.py',
        '-s',
        '-W',
        'ignore:Module already imported:pytest.PytestWarning'
    ])
