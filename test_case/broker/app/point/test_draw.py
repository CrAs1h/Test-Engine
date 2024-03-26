#!/usr/bin/env python
# -*- coding: utf-8 -*-
# @Author: linlvfei2008@126.com
# @Date: 2024/3/24  16:36
# @Describe:

from requests import post

class TestDraw:
    def test_draw(self):
        url = "https://nova-api.nova-x.ca/broker/v3/swap-points/draw"
        header = {
            "token": "eyJ0eXAiOiJKV1QiLCJhbGciOiJIUzI1NiJ9.eyJ0b2tlbktleSI6InVzZXI6and0OmFwcDoyMDIyMTEzMyIsInNhbHQiOiJhMDlkNjMzMjc1MmQ0MjEyYmM4OWQ5ZDNfMTkyLjE2OC42Ni4xNjUiLCJsb2dpblR5cGUiOiJhcHAiLCJzZXNzaW9uSWQiOiJzaGlybzpzZXNzaW9uOmFwcDo3ZDJlMzcwNS01ZDgyLTQ3YjQtYmVkMi1iYWViZTliYzMzOTciLCJ1c2VyTmFtZSI6InNwb3RfMDAwM0BnbWFpbC5jb20iLCJleHAiOjE3MTEyNTAzNjEsInVzZXJJZCI6MjAyMjExMzN9.hmjR9Shjx6VhoPgWSPxMnEHqd98N5aSayFqKAUl8J0w"
        }
        for x in range(0,200):
            result = post(url=url,headers=header)
            print(result.text)
