# _*_ coding: utf-8 _*_
# Time:     2023/9/1 10:00
# Author:   Otter.Lin
# Describe:
import base64
import json
from requests import post


class Purchase:

    def task_1(self):
        t = Token()
        token = t.get_token(index=1)
        token_info = t.jwt_decode(token)

        headers = dict()
        headers['content-type'] = 'application/json'
        headers['token'] = token
        headers['client'] = '3'
        data = {"currency": "usdt", "symbol": "usdt", "current": 1, "target": 4, "amount": "10"}
        result = post(
            'https://test-api.superex.bike/wallet/account-transfers', headers=headers, data=json.dumps(data), verify=False).json()
        print(result)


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
    # Purchase().task_1()
    token  = Token()
    a = token.jwt_decode("eyJ0eXAiOiJKV1QiLCJhbGciOiJIUzI1NiJ9.eyJ0b2tlbktleSI6InVzZXI6and0OmFwcDoyMDIyMTA0MyIsInNhbHQiOiJjZGM2YTVkMzM4MWE0MGE5ODM0NDllOGNfMTkyLjE2OC4xMC42IiwibG9naW5UeXBlIjoiYXBwIiwic2Vzc2lvbklkIjoic2hpcm86c2Vzc2lvbjphcHA6MDBmYmYxYTMtNGNkNS00MThjLWI4ODktYTA5OTJhMDcxYmZlIiwidXNlck5hbWUiOiJ0b3BfMDAwMkBnbWFpbC5jb20iLCJleHAiOjE2OTkwMDE3OTgsInVzZXJJZCI6MjAyMjEwNDN9.ttXKfkCRUHgfvr6H6SwlygLgBLEhQJJep16qSaNsixM")
    print(a)