#!/usr/bin/env python
# -*- coding: utf-8 -*-

# @Author   : linlvfei2008@126.com
# @Time     :2021/12/6  19:42 
# @File     ：api.py
from enum import Enum, unique
from sqlalchemy import Column, INTEGER, VARCHAR, JSON, ForeignKey
from _apps.app.libs.base_model import Base, MixinJSONSerializer


@unique
class ApiType(Enum):
    # 请求方式
    METHOD_POST = 'POST'
    METHOD_GET = 'GET'
    # 接口状态
    API_STATUS_CLOSE = -1
    API_STATUS_VINDICATE = 0
    API_STATUS_OPEN = 1


class Api(Base, MixinJSONSerializer):
    from .service import Service
    from .api_group import ApiGroup
    id = Column(INTEGER, primary_key=True, autoincrement=True)
    api_name = Column(VARCHAR(255), nullable=False, comment='接口名称')
    method = Column(VARCHAR(255), nullable=False, comment='请求类型')
    url = Column(VARCHAR(255), nullable=False, comment='接口地址')
    api_group_id = Column(INTEGER, ForeignKey(ApiGroup.id), nullable=False, comment='分组ID')
    service_id = Column(INTEGER, ForeignKey(Service.id), nullable=True, comment='服务ID')
    params = Column(JSON, nullable=False, comment='请求参数格式')
    params_examples = Column(JSON, nullable=True, comment='请求参数示例示例')
    response_examples = Column(JSON, nullable=True, comment='返回数据格式示例')
    remark = Column(VARCHAR(255), nullable=True, comment='备注')
    tags = Column(VARCHAR(255), nullable=True, comment='服务标签（用于分类，后期可以快速定位涉及到的接口）')
    status = Column(INTEGER, nullable=False, comment='接口状态：-1 关闭，0：维护未启用，1：启用')
