#!/usr/bin/env python
# -*- coding: utf-8 -*-

# @Author  : linlvfei2008@126.com
# @Time    : 2022/2/23 16:33
# @File    ：tags_controller
from _apps.app.model.tags import Tags
from _apps.app.libs.base_model import db
from _apps.app.libs.error_code import Fail


class TagsController:

    @staticmethod
    def add_tag(tag_name, tag_alias, tag_type, status, **kwargs):
        tag = Tags()
        with db.auto_commit():
            tag.tag_name = tag_name
            tag.tag_alias = tag_alias
            tag.tag_type = tag_type
            # 默认关闭
            tag.status = status
            tag.remark = kwargs.get('remark', None)
            db.session.add(tag)

    @staticmethod
    def update_tag(tag_id, **kwargs):
        tag = Tags()
        tag = tag.query.filter_by(id=tag_id).first()
        if tag:
            with db.auto_commit():
                tag.tag_name = kwargs.get('tag_name', None)
                tag.tag_alias = kwargs.get('tag_alias', None)
                tag.tag_type = kwargs.get('tag_type', None)
                # 默认关闭
                tag.status = kwargs.get('status', None)
                tag.remark = kwargs.get('remark', None)
        else:
            return Fail(data='id不存在')

    @staticmethod
    def del_tag(tag_id):
        tag = Tags()
        tag = tag.query.filter_by(id=tag_id).first_or_404()
        with db.auto_commit():
            tag.delete()
