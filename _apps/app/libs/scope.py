#!/usr/bin/env python
# -*- coding: utf-8 -*-

# @Author  : linlvfei2008@126.com
# @Time    : 2022/1/21 15:57
# @File    ：scope
from _apps.app.libs.error_code import AuthFailed, Forbidden

"""
权限的层级由小至大
"""


class Scope:
    user_api = ['user_update', 'user_info', 'update_password', 'mock_api_add']

    allow_api = user_api

    def __add__(self, other):
        self.allow_api = self.allow_api + other.allow_api
        self.allow_api = list(set(self.allow_api))


class UserScope(Scope):
    allow_api = []

    def __init__(self):
        self + Scope()


class ManagerScope(UserScope):
    allow_api = ['user_list']

    def __init__(self):
        super().__init__()
        self + UserScope()


class AdminScope(ManagerScope):
    allow_api = ['user_delete', 'mock_api_add']

    def __init__(self):
        super().__init__()
        self + ManagerScope()


def is_in_scope(scope, endpoint):
    """
    判断权限是否满足
    :param scope: 用户权限等级
    :param endpoint: 当前访问视图函数
    :return:
    """
    if scope == 1:
        scope = 'AdminScope'
    elif scope == 2:
        scope = 'ManagerScope'
    elif scope == 3:
        scope = 'UserScope'
    else:
        raise AuthFailed()

    # 实例化需要的权限类
    scope = globals()[scope]()

    # 允许的权限
    if endpoint in scope.allow_api:
        return True
    else:
        # 临时配置所有访问不受限
        return True
        raise Forbidden(msg='暂无权限')
