#!/usr/bin/env python
# -*- coding: utf-8 -*-

# @Author  : linlvfei2008@126.com
# @Time    : 2022/1/11 10:56
# @File    ：view_token
from time import time

from werkzeug.security import check_password_hash
from jwt import encode

from _apps.setting import JWT_SECRET, JWT_EXPIRY_TIME
from _apps.app.libs.red_print import RedPrint
from _apps.app.validators.forms_user import UserLoginForm
from _apps.app.model.user import User
from _apps.app.libs.error_code import Success, AuthFailed

api = RedPrint('token')


@api.route('', methods=['POST'])
def jwt_create_token():
    """
    # https://www.cnblogs.com/robinunix/p/9976036.html
    :return:
    """
    form = UserLoginForm().validate()

    if form:
        user = User.query.filter_by(login_username=form.login_username.data).first()
        if user:
            if check_password(user.password, form.password.data):
                # 自定义信息
                info = dict()
                info['user_id'] = user.id
                # 权限种类
                info['scope'] = user.scope

                # TOKEN 相关信息
                payload = dict()
                payload["iss"] = "CREATE_BY_FREE_TEST"
                payload["iat"] = int(time())
                payload["exp"] = int(time()) + JWT_EXPIRY_TIME
                payload["sub"] = info

                token = encode(payload, JWT_SECRET, algorithm='HS256')

                return Success(
                    data={
                        'access_token': token,
                        'sub': payload["sub"]
                    }
                )
            else:
                return AuthFailed(data='密码错误')
        else:
            return AuthFailed(data='用户不存在/密码错误')


def check_password(password, raw):
    return check_password_hash(password, raw)
