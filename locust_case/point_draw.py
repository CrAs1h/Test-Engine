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
        headers[
            'token'] = "eyJ0eXAiOiJKV1QiLCJhbGciOiJIUzI1NiJ9.eyJ0b2tlbktleSI6InVzZXI6and0OmFwcDoyMDIyMTEzMyIsInNhbHQiOiJhMDlkNjMzMjc1MmQ0MjEyYmM4OWQ5ZDNfMTkyLjE2OC42Ni4xNjUiLCJsb2dpblR5cGUiOiJhcHAiLCJzZXNzaW9uSWQiOiJzaGlybzpzZXNzaW9uOmFwcDo3ZDJlMzcwNS01ZDgyLTQ3YjQtYmVkMi1iYWViZTliYzMzOTciLCJ1c2VyTmFtZSI6InNwb3RfMDAwM0BnbWFpbC5jb20iLCJleHAiOjE3MTEyNTAzNjEsInVzZXJJZCI6MjAyMjExMzN9.hmjR9Shjx6VhoPgWSPxMnEHqd98N5aSayFqKAUl8J0w"
        result = json.loads(
            self.client.post('/broker/v3/swap-points/draw', headers=headers).text)
        print(result)


class ByUser(HttpUser):
    """
    - 会产生并发用户实例
    - 产生的用户实例会依据规则去执行任务集
    """
    # 定义的任务集
    tasks = [Purchase, ]
    host = 'https://nova-api.nova-x.ca'


if __name__ == '__main__':
    import os
    # debug：调试任务是否可以跑通
    # run_single_user(ByUser)
    os.system('locust -f point_draw.py')