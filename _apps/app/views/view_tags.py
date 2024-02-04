#!/usr/bin/env python
# -*- coding: utf-8 -*-

# @Author  : linlvfei2008@126.com
# @Time    : 2022/2/23 16:32
# @File    ：view_tags
from sqlalchemy import and_
from flask import request

from _apps.app.libs.red_print import RedPrint
from _apps.app.libs.error_code import Success, Fail
from _apps.app.libs.auth_token import auth
from _apps.app.controller.tags_controller import TagsController
from _apps.app.model.tags import Tags
from _apps.app.validators.forms_tags import TagForms, TagUpdateForms

api = RedPrint('tags')


@api.route('/add', methods=['POST'])
@auth.login_required
def add_tag():
    form = TagForms().validate()

    if form.validate():
        if Tags.query.filter(
                and_(
                    Tags.tag_alias == form.tag_alias.data,
                    Tags.tag_type == form.tag_type.data
                )
        ).first():
            return Fail(data='已有相同标签')

        TagsController.add_tag(
            tag_name=form.tag_name.data,
            tag_alias=form.tag_alias.data,
            tag_type=form.tag_type.data,
            status=form.status.data,
            remark=form.remark.data
        )
        return Success(msg='添加标签成功')


@api.route('/update', methods=['POST'])
@auth.login_required
def update_tag():
    form = TagUpdateForms().validate()
    if form.validate():
        TagsController.update_tag(
            tag_id=form.id.data,
            tag_name=form.tag_name.data,
            tag_alias=form.tag_alias.data,
            tag_type=form.tag_type.data,
            status=form.status.data,
            remark=form.remark.data
        )
        return Success(msg='修改标签成功')


@api.route('/delete', methods=['POST'])
@auth.login_required
def tag_delete():
    tag_id = request.json.get('id', None)
    TagsController.del_tag(tag_id)
    return Success(msg='删除成功')


@api.route('/list', methods=['GET'])
@auth.login_required
def tag_list():
    _tag_list = Tags.query.filter_by().all()
    return Success(data=_tag_list)
