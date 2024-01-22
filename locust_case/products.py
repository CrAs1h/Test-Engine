# _*_ coding: utf-8 _*_
# Time:     2023/9/1 10:00
# Author:   Otter.Lin
# Describe:
from random import choice, randint
import base64
import json

from requests import get, post


class Purchase:
    def __init__(self):
        self.t = Token()
        self.base_url = 'https://test-api.superex.bike'
        # 可购买的币种
        self.coin_list = None
        # 所有产品
        self.detail = None
        # 想要购买的产品
        self.product_info = None
        # 针对这个产品用户最大可购买数量
        self.product_max_limit = 0
        # token 与一些详情信息
        token = self.t.get_token(index=randint(1, 5))
        # token = self.t.get_token(index=4)
        token_info = self.t.jwt_decode(token)
        #
        self.headers = dict()
        self.headers['language'] = 'zh-CN'
        self.headers['content-type'] = 'application/json'
        self.headers['Userid'] = str(token_info['userId'])
        self.headers['username'] = token_info['userName']
        self.headers['token'] = token

    def products(self):
        """
        获取可购买的币种
        :return:
        """
        self.coin_list = get(url=self.base_url + '/finance/v3/public/finance/products', headers=self.headers).json()

    def products_detail(self):
        """
        币种下可购买的产品信息
        :return:
        """
        print('\n产品信息...')
        print(f'请求头: {self.headers}')
        coin_info = choice(self.coin_list['data'][0]['items'])
        data = dict()
        data['currency'] = coin_info['currency']
        data['type'] = coin_info['type']
        self.detail = get(
            url=self.base_url + '/finance/v3/public/finance/product',
            headers=self.headers,
            params=data
        ).json()
        print(f'所有可购买的产品: {self.detail}')
        # 选择准备购买的产品
        self.product_info = choice(self.detail['data'])
        print(f'选择的产品: {self.product_info}')

    def get_products_amount(self):
        print('\n获取用户最大购买数量....')
        res = get(url=self.base_url + '/finance/v3/account/limit/' + self.product_info['id'],
                  headers=self.headers).json()
        print(f'返回数据：{res}')
        self.product_max_limit = res['data']
        print(f'最大购买数量:【{self.product_max_limit}】')

    def buy_product(self):
        """
        根據用戶的最大数量，最小的产品申购额，来购买产品
        :return:
        """
        # 最小购买数量
        product_min_limit = int(self.product_info['lowAmount'])
        product_max_limit = int(self.product_max_limit)
        x = 20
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
        data['id'] = self.product_info['id']
        data['amount'] = amount
        data['isRenew'] = 0
        print(f'请求数据: {data}')
        buy_info = post(url=self.base_url + '/finance/v3/product/purchase', headers=self.headers,
                        data=json.dumps(data)).json()
        print(f'返回数据: {buy_info}')
        assert buy_info['code'] == 200
        assert buy_info['msg'] == 'Operation Successful'

    def run(self):
        print('\n' + '* ' * 60)
        self.products()
        self.products_detail()
        self.get_products_amount()
        self.buy_product()
        print('\n' + '* ' * 60 + '\n')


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
    # Purchase().run()
    a = 'eyJ0eXAiOiJKV1QiLCJhbGciOiJIUzI1NiJ9.eyJ0b2tlbktleSI6InVzZXI6and0OnBjOjIwMjIxMDIxIiwic2FsdCI6IjllN2E4ZTk5ODE3ODQ3MmY4M2UwMWU4ZV8xOTIuMTY4LjEwLjEzNyIsImxvZ2luVHlwZSI6InBjIiwic2Vzc2lvbklkIjoic2hpcm86c2Vzc2lvbjpwYzo1OGFmYjM0NC1iYWQ5LTQzOGEtODM2OC04OWQzMzQ4ZjkxYmUiLCJ1c2VyTmFtZSI6InRlc3RfZW5naW5lXzAwMDFAZ21haWwuY29tIiwiZXhwIjoxNzA1NjQ3ODkwLCJ1c2VySWQiOjIwMjIxMDIxfQ.xM_4U47NIvsnAAgMF4q7BwBButItM-6L-1p4ZskA7Ks'
    t = Token().jwt_decode(a)
    print(t)