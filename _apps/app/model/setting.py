#!/usr/bin/env python
# -*- coding: utf-8 -*-

# @Author  : linlvfei2008@126.com
# @Time    : 2021/12/7 15:52
# @File    ：setting.py
from enum import Enum, unique

from sqlalchemy import Column, INTEGER, VARCHAR, JSON

from _apps.app.libs.base_model import Base, MixinJSONSerializer


@unique
class SettingStatus(Enum):
    # 配置状态
    SETTING_STATUS_DISABLE = -1
    SETTING_STATUS_ENABLE = 1


class Setting(Base, MixinJSONSerializer):
    id = Column(INTEGER, primary_key=True, autoincrement=True)
    setting_name = Column(VARCHAR(255), nullable=False, comment='配置名称')
    setting_key = Column(VARCHAR(255), nullable=False, comment='配置标识')
    setting_value = Column(JSON, nullable=False, comment='配置内容JSON')
    status = Column(INTEGER, nullable=False, comment='状态：-1 禁用，1：启用')
