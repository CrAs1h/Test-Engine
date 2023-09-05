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
    def purchase_task_set(self):
        print('\n' + '* ' * 60)
        t = Token()
        token = t.get_token(index=randint(1, 3))
        # token = self.t.get_token(index=4)
        token_info = t.jwt_decode(token)
        #
        headers = dict()
        headers['language'] = 'zh-CN'
        headers['content-type'] = 'application/json'
        headers['Userid'] = str(token_info['userId'])
        headers['username'] = token_info['userName']
        # headers['token'] = token
        headers['x-api-key'] = t.get_auth_token(randint(1, 3))

        """
        获取可购买的币种
        :return:
        """
        print('\n获取可购买的币种...')
        coin_list = json.loads(self.client.get('/finance/v3/public/finance/products', headers=headers).text)

        """
        币种下可购买的产品信息
        :return:
        """
        print('\n产品信息...')
        print(f'请求头: {headers}')
        coin_info = choice(coin_list['data'][0]['items'])
        data = dict()
        data['currency'] = coin_info['currency']
        data['type'] = coin_info['type']
        detail = json.loads(self.client.get(
            url='/finance/v3/public/finance/product',
            headers=headers,
            params=data
        ).text)
        print(f'所有可购买的产品: {detail}')
        # 选择准备购买的产品
        product_info = choice(detail['data'])
        print(f'选择的产品: {product_info}')

        print('\n获取用户最大购买数量....')
        res = json.loads(self.client.get(
            url='/finance/v3/account/limit/' + product_info['id'],
            headers=headers
        ).text)
        print(f'返回数据：{res}')
        product_max_limit = res['data']
        print(f'最大购买数量:【{product_max_limit}】')

        """
        根據用戶的最大数量，最小的产品申购额，来购买产品
        :return:
        """
        # 最小购买数量
        product_min_limit = int(product_info['lowAmount'])
        product_max_limit = int(product_max_limit)
        x = 5
        if product_max_limit < product_min_limit:
            print('【当前产品无可购买额度】')
            return
        elif product_min_limit > int(product_max_limit / x):
            # 如果随机最大值小于最小值  那么就用最小可够金额
            amount = product_min_limit
        else:
            # 随机购买一定数量
            amount = randint(product_min_limit, int(product_max_limit / x))
        print(f'当前产品准备购买：【{amount}】')
        print('\n开始购买....')
        data = dict()
        data['id'] = product_info['id']
        data['amount'] = amount
        data['isRenew'] = 0
        print(f'请求数据: {data}')
        buy_info = json.loads(self.client.post(url='/finance/v3/product/purchase', headers=headers,
                                               data=json.dumps(data)).text)
        print(f'返回数据: {buy_info}')
        print('\n' + '* ' * 60 + '\n')

        # 断言
        if buy_info['code'] == 200:
            assert buy_info['code'] == 200
            assert buy_info['msg'] == 'Operation Successful'
        elif buy_info['code'] == 500:
            assert buy_info['msg'] == '重复提交'
        else:
            raise AssertionError(f'无法判断断言准确性返回信息【{buy_info}】')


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
    def get_auth_token(index):
        """
        获取某个用户的TOKEN
        :param index:
        :return:
        """
        with open(f'../../cache/app_000{index}_api_key', "r", encoding="utf-8") as f:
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
