#!/usr/bin/env python
# -*- coding: utf-8 -*-

# @Author  : linlvfei2008@126.com
# @Time    : 2022/1/11 14:53
# @Site    : https://gitee.com/chunhuayuyun
# @File    ：auth_token.py
from jwt import decode
from jwt.exceptions import ExpiredSignatureError, InvalidSignatureError, DecodeError
from flask_httpauth import HTTPTokenAuth
from flask import g, request

from _apps.setting import JWT_SECRET
from _apps.app.libs.error_code import AuthFailed
from _apps.app.libs.scope import is_in_scope

auth = HTTPTokenAuth()


@auth.verify_token
def jwt_verify_token(token):
    """
    # 校验JWT
    :param token: Authorization
    :return:
    """
    try:
        payload = decode(token, JWT_SECRET, algorithms='HS256')
        # Token 验证通过
        if payload:
            # 校验权限
            is_in_scope(payload['sub']['scope'], request.endpoint)
            # g 变量线程隔离
            g.user_id = payload['sub']['user_id']
            g.scope = payload['sub']['scope']
            return True
        else:
            raise AuthFailed()
    except (ExpiredSignatureError, InvalidSignatureError, DecodeError):
        raise AuthFailed()
