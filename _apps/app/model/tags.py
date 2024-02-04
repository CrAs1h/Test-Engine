#!/usr/bin/env python
# -*- coding: utf-8 -*-

# @Author  : linlvfei2008@126.com
# @Time    : 2022/2/23 16:28
# @File    ：tags.py
from enum import Enum

from sqlalchemy import Column, INTEGER, VARCHAR

from _apps.app.libs.base_model import Base, MixinJSONSerializer


class TagsType(Enum):
    # 标签类型
    TAG_SERVICE = 1
    TAG_INTERFACE = 2
    # 标签状态
    TAG_STATUS_CLOSE = -1
    TAG_STATUS_VINDICATE = 0
    TAG_STATUS_OPEN = 1


class Tags(Base, MixinJSONSerializer):
    id = Column(INTEGER, primary_key=True, autoincrement=True)
    tag_name = Column(VARCHAR(255), nullable=False, comment='标签中文名称')
    tag_type = Column(INTEGER, nullable=False, comment='标签分类：1 服务标签，2：接口标签')
    tag_alias = Column(VARCHAR(255), nullable=False, comment='标签唯一名称')
    remark = Column(VARCHAR(255), nullable=True, comment='备注')
    status = Column(INTEGER, nullable=False, comment='接口状态：-1 关闭，0：维护未启用，1：启用')
