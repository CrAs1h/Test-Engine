#!/usr/bin/env python
# -*- coding: utf-8 -*-

# @Author  : linlvfei2008@126.com
# @Time    : 2022/7/26 16:31
# @File    ：mock_api
from enum import IntEnum, unique
from sqlalchemy import Column, INTEGER, VARCHAR, JSON, ForeignKey
from _apps.app.libs.base_model import Base, MixinJSONSerializer


@unique
class MockApiType(IntEnum):
    STATUS_CLOSE = -1
    STATUS_VINDICATE = 0
    STATUS_OPEN = 1


class MockApi(Base, MixinJSONSerializer):
    from .service import Service
    id = Column(INTEGER, primary_key=True, autoincrement=True)
    service_id = Column(INTEGER, ForeignKey(Service.id), nullable=True, comment='服务ID')
    api_name = Column(VARCHAR(255), nullable=False, comment='接口名称')
    url = Column(VARCHAR(255), nullable=False, comment='接口地址')
    method = Column(VARCHAR(255), nullable=False, comment='接口地址')
    params_examples = Column(JSON, nullable=True, comment='请求参数示例示例')
    response_examples = Column(JSON, nullable=True, comment='返回数据格式示例')
    remark = Column(VARCHAR(255), nullable=True, comment='备注')
    status = Column(INTEGER, nullable=False, comment='接口状态：-1 关闭，0：维护未启用，1：启用')
