#!/usr/bin/env python
# -*- coding: utf-8 -*-

# @Author  : linlvfei2008@126.com
# @Time    : 2022/8/5 16:31
# @File    ：mock_api_record
from sqlalchemy import Column, INTEGER, VARCHAR, JSON
from _apps.app.libs.base_model import Base, MixinJSONSerializer


class MockApiRecord(Base, MixinJSONSerializer):
    id = Column(INTEGER, primary_key=True, autoincrement=True)
    request_api_name = Column(VARCHAR(255), nullable=True, comment='接口名称')
    request_url = Column(VARCHAR(255), nullable=False, comment='接口地址')
    request_method = Column(VARCHAR(255), nullable=False, comment='请求方式')
    request_params = Column(JSON, nullable=True, comment='请求参数示例示例')
    response_data = Column(JSON, nullable=True, comment='返回数据格式示例')
    response_code = Column(INTEGER, nullable=False, comment='请求状态码')
    response_source = Column(VARCHAR(255), nullable=False, comment='接口地址')
