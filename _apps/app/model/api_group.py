#!/usr/bin/env python
# -*- coding: utf-8 -*-

# @Author   : linlvfei2008@126.com
# @Time     :2021/12/6  19:42 
# @File     ：api.py
from enum import Enum, unique
from sqlalchemy import Column, INTEGER, VARCHAR
from _apps.app.libs.base_model import Base, MixinJSONSerializer


# 不允许重复
@unique
class ApiGroupType(Enum):
    pass


class ApiGroup(Base, MixinJSONSerializer):
    id = Column(INTEGER, primary_key=True, autoincrement=True)
    group_name = Column(VARCHAR(255), nullable=False, comment='分组名称')
    prent_group_id = Column(VARCHAR(255), nullable=True, default=0, comment='父ID')
