# _*_ coding: utf-8 _*_
# Time:     2023/11/13 17:50
# Author:   Otter.Lin
# Describe:
import base64
import json

from locust import TaskSet, HttpUser, task, run_single_user
from utils.context_function.context import Context


class Purchase(TaskSet):
    @task
    def task_1(self):
        headers = dict()
        headers['language'] = 'zh-TC'
        headers['userId'] = '20220957'
        headers['content-type'] = 'application/x-www-form-urlencoded'
        # headers['x-api-key'] = Context.get_api_key('0001')
        headers[
            'token'] = 'eyJ0eXAiOiJKV1QiLCJhbGciOiJIUzI1NiJ9.eyJ0b2tlbktleSI6InVzZXI6and0OnBjOjIwMjIwOTU3Iiwic2FsdCI6ImI0Y2EzMTBmOTEwODQyMzFhNGUwY2M5Zl8xOTIuMTY4LjEwLjYiLCJsb2dpblR5cGUiOiJwYyIsInNlc3Npb25JZCI6InNoaXJvOnNlc3Npb246cGM6ZTM2NGFkZTMtMWIyNy00YjUzLWJiZDktMGIxMTJhOGM5MTA5IiwidXNlck5hbWUiOiJ0ZXN0X2VuZ2luZV8wMDAxQGdtYWlsLmNvbSIsImV4cCI6MTY5OTkyNzk4MCwidXNlcklkIjoyMDIyMDk1N30.kwJT1D_hhaJH6H1iJ2Pb_BGPwygE9wh_K-FhbvUZiRc'
        data = {"tradeType": 2}
        result = json.loads(
            self.client.post('/broker/v3/settlement-center/withdraw', headers=headers, data=data).text)
        print(result)


class ByUser(HttpUser):
    """
    - 会产生并发用户实例
    - 产生的用户实例会依据规则去执行任务集
    """
    # 定义的任务集
    tasks = [Purchase, ]
    host = 'https://test-api.superex.bike'


if __name__ == '__main__':
    # debug：调试任务是否可以跑通
    run_single_user(ByUser)
