# _*_ coding: utf-8 _*_
# Time:     2024/1/10 16:20
# Author:   Otter.Lin
# Describe:
import allure
from decimal import Decimal
import pytest
from time import sleep

from model.superex_broker import SuperexBroker, SuperexBrokerCustom
from utils.requests_tools.xxl_job_request import XXLJobRequest
from requests import get


@allure.epic("代理商")
@allure.feature("定时任务")
@allure.severity("normal")
class TestCheckTimer:
    """
    范围昨日 7 点到今日7点
    根据用户ID 和 交易对进行分组
    """
    # TODO 间隔时间秒( <)
    _time = 6

    # TODO 不写等于全部
    start_time = '2024-01-14 07:00:00'
    end_time = '2024-01-15 07:00:00'

    normal_user_list = []
    broker_user_list = []

    x = XXLJobRequest

    @pytest.mark.skip
    @allure.story("常规订单刷单检查")
    def test_check_normal(self):
        # 获取当前资金
        TestCheckTimer.normal_user_list = SuperexBroker.normal_user_assets()

        process_list = []

        # 根据用户ID 和 交易对分组查询
        symbol_list = SuperexBrokerCustom.filter_broker_normal_swap_record_group(self.start_time, self.end_time)

        for symbol in symbol_list:

            order_list = SuperexBroker.normal_swap_record(
                user_id=symbol['user_id'], symbol=symbol['symbol'],
                order_create_time=f"between '{self.start_time}' and '{self.end_time}'",
                order_by='order_create_time asc',
                status=0,
                correction_status=1
            )

            """
            分组
            """
            index = 0
            all_group = []
            one = []
            for order in order_list:
                # TODO 如果是最后一条则跳过,且当前不是连续的
                if len(order_list) == index + 1 and len(one) == 0:
                    break
                order_time = order['order_create_time']
                try:
                    last_order_time = order_list[index + 1]['order_create_time']
                except IndexError:
                    # 代表是最后一跳 且 没有下一跳了
                    if len(one) != 0:
                        # 如果是最后一跳且之前是连续的，那这条要加入
                        one.append(order)
                        all_group.append(one)
                        # one = []
                    break
                # 相差时间
                delta = (last_order_time - order_time).total_seconds()

                if delta < self._time:
                    one.append(order)
                if len(one) > 0 and delta >= self._time:
                    one.append(order)
                    all_group.append(one)
                    one = []
                index += 1

            """
            判断正负号
            """
            if len(all_group) != 0:
                pass
            for group in all_group:
                check_flag = None
                is_modify = False
                for one in group:
                    # 正
                    if one['trade_type'] in (1, 4):
                        flag = True
                    # 负
                    else:
                        flag = False
                    if check_flag is not None and check_flag != flag:
                        # 状态发生变化
                        is_modify = True
                    check_flag = flag
                # 修改
                if is_modify:
                    for item in group:
                        process_list.append((item['id'], item['order_create_time']))
                        self.modify_amount(1, 1, item['inviter_id'], item['fee_currency'], item['inviter_price'], 1)
                        self.modify_amount(2, 1, item['user_id'], item['fee_currency'], item['invitee_price'], 1)
        print(process_list)
        print(len(process_list))
        # TODO 请求接口
        result = get(url='http://10.96.62.214/v3/private/normal_rebate-limit')
        print(result.elapsed)
        print(result.json())
        print(len(result.json()))
        sleep(10)
        """
        最后做断言
        """
        # 等待 10 秒
        # sleep(1)

        for item in self.normal_user_list:
            SuperexBroker.normal_user_assets(
                user_type=item['user_type'], trade_type=item['trade_type'], user_id=item['user_id'],
                currency=item['currency'], pending=item['pending'], settled=item['settled'],
                withdrawal=item['withdrawal'], total=item['total'], _assert=True
            )

    # @pytest.mark.skip
    @allure.story("代理商订单刷单检查")
    def test_check_broker(self):
        # 获取当前资金
        TestCheckTimer.broker_user_list = SuperexBroker.user_assets()

        process_list = []
        # 根据用户ID 和 交易对分组查询
        symbol_list = SuperexBrokerCustom.filter_broker_swap_record_group(self.start_time, self.end_time)

        for symbol in symbol_list:

            order_list = SuperexBroker.swap_record(
                user_id=symbol['user_id'], symbol=symbol['symbol'],
                order_create_time=f"between '{self.start_time}' and '{self.end_time}'",
                order_by='order_create_time asc',
                status=0,
                correction_status=1
            )

            """
            分组
            """
            index = 0
            all_group = []
            one = []
            for order in order_list:
                # TODO 如果是最后一条则跳过,且当前不是连续的
                if len(order_list) == index + 1 and len(one) == 0:
                    break
                order_time = order['order_create_time']
                try:
                    last_order_time = order_list[index + 1]['order_create_time']
                except IndexError:
                    # 代表是最后一跳 且 没有下一跳了
                    if len(one) != 0:
                        # 如果是最后一跳且之前是连续的，那这条要加入
                        one.append(order)
                        all_group.append(one)
                        # one = []
                    break
                # 相差时间
                delta = (last_order_time - order_time).total_seconds()

                if delta < self._time:
                    one.append(order)
                if len(one) > 0 and delta >= self._time:
                    one.append(order)
                    all_group.append(one)
                    one = []
                index += 1

            """
            判断正负号
            """
            if len(all_group) != 0:
                print(all_group)
            for group in all_group:
                check_flag = None
                is_modify = False
                for one in group:
                    # 正
                    if one['trade_type'] in (1, 4):
                        flag = True
                    # 负
                    else:
                        flag = False
                    if check_flag is not None and check_flag != flag:
                        # 状态发生变化
                        is_modify = True
                    check_flag = flag
                # 修改
                if is_modify:
                    for item in group:
                        process_list.append((item['id'], item['trade_type'], item['order_create_time']))
                        self.modify_amount(1, 1, item['broker_user_id'], item['fee_currency'], item['broker_price'], 2)
                        self.modify_amount(2, 1, item['user_id'], item['fee_currency'], item['user_price'], 2)

        """
        最后做断言
        """
        print(process_list)
        print(len(process_list))
        # TODO 请求接口
        result = get(url='http://10.96.62.214/v3/private/rebate-limit')
        # print(result.text)
        # print(len(result.json()['data']))
        sleep(10)

        for item in self.broker_user_list:
            SuperexBroker.user_assets(user_type=item['user_type'], trade_type=item['trade_type'],
                                      user_id=item['user_id'], currency=item['currency'], pending=item['pending'],
                                      settled=item['settled'], withdrawal=item['withdrawal'], total=item['total'],
                                      _assert=True)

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
        if _type == 1:
            _list = self.normal_user_list
        else:
            _list = self.broker_user_list

        for t in _list:
            temp = t
            if (t['user_type'] == user_type and t['trade_type'] == trade_type and t['user_id'] == user_id
                    and t['currency'] == currency):
                temp['pending'] = temp['pending'] - amount
                temp['total'] = temp['total'] - amount
                if _type == 1:
                    # 常规
                    TestCheckTimer.normal_user_list[index] = temp
                else:
                    TestCheckTimer.broker_user_list[index] = temp
                break
            index += 1


if __name__ == '__main__':
    pass
