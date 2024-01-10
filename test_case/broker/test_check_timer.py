# _*_ coding: utf-8 _*_
# Time:     2024/1/10 16:20
# Author:   Otter.Lin
# Describe:
import allure

from datetime import datetime
from decimal import Decimal
from model.superex_broker import SuperexBroker


@allure.epic("代理商")
@allure.feature("定时任务")
@allure.severity("normal")
class TestCheckTimer:
    """
    范围昨日 7 点到今日7点
    根据用户ID 和 交易对进行分组
    """
    # TODO 间隔时间秒(包含 <=)
    _time = 30
    # TODO 不写等于全部
    start_time = '2020-01-01 00:00:00'
    end_time = '2099-01-01 00:00:00'

    normal_user_list = []
    broker_user_list = []

    def setup_class(self):
        TestCheckTimer.normal_user_list = SuperexBroker.normal_user_assets()
        TestCheckTimer.broker_user_list = SuperexBroker.user_assets()

    @allure.story("常规订单刷单检查")
    def test_check_timer(self):
        # 两个状态没加
        order_list = SuperexBroker.swap_record(order_create_time=f"between '{self.start_time}' and '{self.end_time}'",
                                               order_by='order_create_time asc')
        index = 0
        all_group = []
        one = []
        for order in order_list:
            # TODO 如果是最后一条则跳过
            if len(order_list) == index + 1:
                break
            order_time = order['order_create_time']
            last_order_time = order_list[index + 1]['order_create_time']
            # 相差时间
            delta = (last_order_time - order_time).total_seconds()

            if delta <= 30:
                one.append(order)
            if len(one) > 0 and delta > 30:
                one.append(order)
                all_group.append(one)
                one = []
            index += 1

        for group in all_group:
            check_flag = None
            for one in group:
                # 正
                if one['trade_type'] in (1,3):
                    flag = True
                # 负
                else:
                    flag = False
                if check_flag is not None and check_flag!=flag:
                    # 状态发生变化
                    print(1)
                check_flag = flag

    @allure.story("代理商订单刷单检查")
    def test_check_timer1(self):
        SuperexBroker.swap_record(order_create_time=f"between '{self.start_time}' and '{self.end_time}'")

    def modify_amount(self, user_type: int, trade_type: int, user_id: int, currency: str, amount: Decimal, _type: int):
        """
        扣减金额
        :param user_type:
        :param trade_type:
        :param user_id:
        :param currency:
        :param amount:
        :param _type: 1 常规   2 代理商
        :return:
        """
        index = 0
        for t in self.normal_user_list:
            temp = t
            if t['user_type'] == user_type and t['trade_type'] == trade_type and t['user_id'] == user_id and t[
                'currency'] == currency:
                temp['pending'] = temp['pending'] - amount
                TestCheckTimer.normal_user_list[index] = temp
                break
            index += 1


if __name__ == '__main__':
    pass
