#!/usr/bin/env python
# -*- coding: utf-8 -*-

# @Author  : linlvfei2008@126.com
# @Time    : 2021/12/7 15:58
# @File    ：setting_controller
from _apps.app.libs.base_model import db
from _apps.app.model.setting import Setting, SettingStatus


class SettingController:
    """
    配置服务
    """

    @staticmethod
    def add_setting(setting_name, setting_key, setting_value):
        """
        新增配置
        :param setting_name:
        :param setting_key:
        :param setting_value:
        :return:
        """
        setting = Setting()
        with db.auto_commit():
            setting.setting_name = setting_name
            setting.setting_key = setting_key
            setting.setting_value = setting_value
            # 默认关闭
            setting.status = SettingStatus.SETTING_STATUS_DISABLE.value
            db.session.add(setting)

    @staticmethod
    def del_setting(setting_id):
        """
        删除配置
        :param setting_id:
        :return:
        """
        setting = Setting()
        setting = setting.query.filter_by(id=setting_id).first()
        with db.auto_commit():
            setting.delete()

    @staticmethod
    def update_setting(setting_id, **kwargs):
        """
        更新配置信息
        :param setting_id:
        :param kwargs:
        :return:
        """
        setting = Setting()
        setting = setting.query.filter_by(id=setting_id).first()
        with db.auto_commit():
            setting.setting_name = kwargs.get('setting_name', None)
            setting.setting_key = kwargs.get('setting_key', None)
            setting.setting_value = kwargs.get('setting_value', None)
            setting.status = kwargs.get('status', None)
