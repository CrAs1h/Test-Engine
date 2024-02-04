#!/usr/bin/env python
# -*- coding: utf-8 -*-

# @Author   : linlvfei2008@126.com
# @Time     :2021/12/6  19:42 
# @File     ：user.py
from enum import IntEnum

from sqlalchemy import Column, INTEGER, VARCHAR, SMALLINT
from werkzeug.security import generate_password_hash

from _apps.app.libs.base_model import Base


class UserStatus(IntEnum):
    # 用户状态
    USER_STATUS_DISABLE = -1
    USER_STATUS_ENABLE = 1
    # 用户权限配置
    USER_SCOPE_ADMIN = 1
    USER_SCOPE_SIMPLE_ADMIN = 2
    USER_SCOPE_USER = 3


class User(Base):
    id = Column(INTEGER, primary_key=True, autoincrement=True)
    nickname = Column(VARCHAR(255), nullable=True, comment='昵称')
    login_username = Column(VARCHAR(255), nullable=False, comment='登录名')
    email = Column(VARCHAR(255), nullable=True, comment='邮箱')
    _password = Column('password', VARCHAR(255), nullable=False, comment='密码')
    head_img = Column(VARCHAR(255), nullable=True, comment='头像')
    scope = Column(SMALLINT, nullable=False, comment='身份权限： 1：超级管理员   2：次级管理员  3：普通操作员')
    status = Column(SMALLINT, nullable=False, comment='状态：-1 禁用，1：启用')

    def keys(self):
        # 使用dict函数默认调用的方法
        return ['id', 'nickname', 'email', 'head_img', 'status']

    def __getitem__(self, item):
        # 当遇到  Object['x'] 的时候会默认调用此方法取得类变量，不同于Object.__dict__拿的是 实例变量
        return getattr(self, item)

    @property
    def password(self):
        # 读写分离
        return self._password

    @password.setter
    def password(self, raw):
        # 读写分离，写入后变成加密参数
        self._password = generate_password_hash(raw)
