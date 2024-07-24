#!/usr/bin/env python
# -*- coding: utf-8 -*-

# @Author  : linlvfei2008@126.com
# @Time    : 2021/12/3 15:17
# @Site    : https://gitee.com/chunhuayuyun
# @File    ：setting.py
SQLALCHEMY_DATABASE_URL = 'mysql+mysqlconnector://root:TaMysql123456.@110.40.132.214:3306/test_engine?autocommit=true'
SQLALCHEMY_POOL_SIZE = 8
# 定时间隔
CLOCK_TIME = 10
# JWT_签名
JWT_SECRET = '228IHJKhJmk546REG1D2S3W546'
# JWT有效时间（秒）
JWT_EXPIRY_TIME = 3600 * 24 * 365

