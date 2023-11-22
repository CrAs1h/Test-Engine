# _*_ coding: utf-8 _*_
# Time:     2023/11/14 10:37
# Author:   Otter.Lin
# Describe:
from requests import post, get
from json import dumps
from time import sleep


class ForWithdraw:
    def for_withdraw(self):
        base_url = 'https://test-api.superex.bike'
        headers = dict()
        headers['language'] = 'zh-TC'
        headers['userId'] = '20221043'
        headers['content-type'] = 'application/x-www-form-urlencoded'
        headers[
            'token'] = 'eyJ0eXAiOiJKV1QiLCJhbGciOiJIUzI1NiJ9.eyJ0b2tlbktleSI6InVzZXI6and0OnBjOjIwMjIwOTU3Iiwic2FsdCI6ImI0Y2EzMTBmOTEwODQyMzFhNGUwY2M5Zl8xOTIuMTY4LjEwLjYiLCJsb2dpblR5cGUiOiJwYyIsInNlc3Npb25JZCI6InNoaXJvOnNlc3Npb246cGM6ZTM2NGFkZTMtMWIyNy00YjUzLWJiZDktMGIxMTJhOGM5MTA5IiwidXNlck5hbWUiOiJ0ZXN0X2VuZ2luZV8wMDAxQGdtYWlsLmNvbSIsImV4cCI6MTY5OTkyNzk4MCwidXNlcklkIjoyMDIyMDk1N30.kwJT1D_hhaJH6H1iJ2Pb_BGPwygE9wh_K-FhbvUZiRc'
        data = {"tradeType": 2}

        for _ in range(0, 1000):
            sleep(0.1)
            result = post(url=base_url + '/broker/v3/settlement-center/withdraw', data=data, headers=headers)
            print(result.text)

    def test(self):
        base_url = 'https://test-api.superex.bike' + "/v3/private/init/userInvitationCount?minId=0&maxId=13&key=novaxInitOldData"
        result = get(url=base_url)
        print(result.text)


if __name__ == '__main__':
    t = ForWithdraw()
    t.for_withdraw()
    # t.test()
