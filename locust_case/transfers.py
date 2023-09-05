# _*_ coding: utf-8 _*_
# Time:     2023/9/1 10:00
# Author:   Otter.Lin
# Describe:
from random import choice, randint
import base64
import json

from locust import TaskSet, HttpUser, task, run_single_user


class Purchase(TaskSet):
    @task
    def task_1(self):
        t = Token()
        token = t.get_token(index=1)
        token_info = t.jwt_decode(token)

        headers = dict()
        headers['language'] = 'zh-CN'
        headers['content-type'] = 'application/json'
        headers['Userid'] = str(token_info['userId'])
        headers['username'] = token_info['userName']
        headers['token'] = token
        data = {"currency": "usdt", "symbol": "usdt", "current": 1, "target": 4, "amount": "77"}
        result = json.loads(self.client.post('/wallet/account-transfers', headers=headers, data=json.dumps(data)).text)
        print(result)

    @task
    def task_2(self):
        t = Token()
        token = t.get_token(index=1)
        token_info = t.jwt_decode(token)
        headers = dict()
        headers['language'] = 'zh-CN'
        headers['content-type'] = 'application/json'
        headers['Userid'] = str(token_info['userId'])
        headers['username'] = token_info['userName']
        headers['token'] = token
        data = {"currency": "usdt", "symbol": "usdt", "current": 4, "target": 1, "amount": "99"}
        result = json.loads(self.client.post('/wallet/account-transfers', headers=headers, data=json.dumps(data)).text)
        print(result)


class ByUser(HttpUser):
    """
    - 会产生并发用户实例
    - 产生的用户实例会依据规则去执行任务集
    """
    # 定义的任务集
    tasks = [Purchase, ]
    host = 'https://test-api.superex.bike'


class Token:
    @staticmethod
    def get_token(index):
        """
        获取某个用户的TOKEN
        :param index:
        :return:
        """
        with open(f'../../cache/app_000{index}_token', "r", encoding="utf-8") as f:
            t = f.read()
        return t

    @staticmethod
    def jwt_decode(token_jwt='Bearer eyJ0eXAiOiJ..'):
        """
        将Jwt解析，返回payload里面的内容，payload 包含
        sub,iss,aud,jti,iat,nbf,exp,user_id,member_id
        :param token_jwt:
        :return: 返回dict类型的 payload
        """
        try:
            token_jwt = str('Bearer' + token_jwt).split('.')[1] + '=='
            payload = str(base64.b64decode(token_jwt, validate=True))
            payload = json.loads(payload.lstrip('b\'').rstrip('\''))
        except Exception:
            raise ValueError("Jwt_Token解析失败，请检查")

        return payload


if __name__ == '__main__':
    # debug：调试任务是否可以跑通
    run_single_user(ByUser)
