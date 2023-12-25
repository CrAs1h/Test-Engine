#!/usr/bin/env python
# -*- coding: utf-8 -*-

# @Author  : linlvfei2008@126.com
# @Time    : 2022/1/10 14:56
# @File    ：error
from flask import request, json
from werkzeug.exceptions import HTTPException


class APIException(HTTPException):
    code = 500
    msg = 'sorry, we made a mistake (*￣︶￣)!'
    data = None

    def __init__(self, msg=None, code=None, data=None, headers=None):
        if code:
            self.code = code
        if data:
            self.data = data
        if msg:
            self.msg = msg
        if headers:
            pass
        super(APIException, self).__init__(msg, None)

    def get_body(self, environ=None, scope=None):
        # 返回指定
        body = dict(
            msg=self.msg,
            data=self.data,
            request=request.method + ' ' + self.get_url_no_param()
        )
        text = json.dumps(body)
        return text

    def get_headers(self, environ=None, scope=None):
        # 返回指定的Headers
        return [('Content-Type', 'application/json')]

    @staticmethod
    def get_url_no_param():
        # 获得请求路径
        full_path = str(request.full_path)
        main_path = full_path.split('?')
        return main_path[0]
