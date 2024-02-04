#!/usr/bin/env python
# -*- coding: utf-8 -*-

# @Author  : linlvfei2008@126.com
# @Time    : 2021/03/07 16:04
# @Site    : https://gitee.com/chunhuayuyun
# @File    ：api_controller.py
from _apps.app.model.api_group import ApiGroup
from _apps.app.libs.base_model import db
from _apps.app.libs.error_code import Fail


class ApiGroupController:
    @staticmethod
    def api_group_add(group_name, prent_group_id):
        api_group = ApiGroup()
        with db.auto_commit():
            api_group.group_name = group_name
            api_group.prent_group_id = prent_group_id
            db.session.add(api_group)

    @staticmethod
    def api_group_update(group_id, group_name, prent_group_id):
        api_group = ApiGroup()
        api_group = api_group.query.filter_by(id=group_id).first()
        if api_group:
            with db.auto_commit():
                api_group.group_name = group_name
                api_group.prent_group_id = prent_group_id
        else:
            return Fail(data='id不存在')

    @staticmethod
    def api_group_delete(ident):
        api_group = ApiGroup()
        api_group = api_group.query.filter_by(id=ident).first_or_404()
        with db.auto_commit():
            api_group.delete()
