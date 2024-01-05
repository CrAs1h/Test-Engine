# _*_ coding: utf-8 _*_
# Time:     2023/11/13 17:50
# Author:   Otter.Lin
# Describe:
import os
# https://zhuanlan.zhihu.com/p/530985154
from locust import TaskSet, HttpUser, task, run_single_user


class Purchase(TaskSet):
    @task
    def task_1(self):
        result = self.client.get('')

    @task
    def task_2(self):
        result = self.client.get('/test')


class ByUser(HttpUser):
    """
    - 会产生并发用户实例
    - 产生的用户实例会依据规则去执行任务集
    """
    # 定义的任务集
    tasks = [Purchase, ]
    host = 'http://150.158.3.6/'


if __name__ == '__main__':
    # debug：调试任务是否可以跑通
    run_single_user(ByUser)
    # os.system('locust -f nginx.py --slave --master-host=150.158.3.6')
