#!/usr/bin/env python
# -*- coding: utf-8 -*-

# @Author   : linlvfei2008@126.com
# @Time     :2021/12/6  19:42 
# @File     ：service.PY
# @Site     : https://gitee.com/chunhuayuyun
from enum import Enum, unique

from sqlalchemy import Column, INTEGER, VARCHAR

from _apps.app.libs.base_model import Base, MixinJSONSerializer


@unique
class ServiceType(Enum):
    # 服务状态
    SERVICE_STATUS_CLOSE = -1
    SERVICE_STATUS_VINDICATE = 0
    SERVICE_STATUS_OPEN = 1


class Service(Base, MixinJSONSerializer):
    id = Column(INTEGER, primary_key=True, autoincrement=True)
    service_name = Column(VARCHAR(255), nullable=False, comment='服务名称')
    service_alias = Column(VARCHAR(255), nullable=False, comment='服务别名')
    status = Column(INTEGER, nullable=False, comment='服务状态：-1 关闭，0：维护未启用，1：启用')
    remark = Column(VARCHAR(255), nullable=True, comment='备注')
    tags = Column(VARCHAR(255), nullable=True, comment='服务标签,（用于分类，后期可以快速定位涉及到的接口）')
