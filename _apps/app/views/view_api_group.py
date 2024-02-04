#!/usr/bin/env python
# -*- coding: utf-8 -*-

# @Author  : linlvfei2008@126.com
# @Time    : 2022/3/7 17:12
# @File    ：view_api_group
from flask import request

from _apps.app.model.api_group import ApiGroup
from _apps.app.model.api import Api
from _apps.app.libs.red_print import RedPrint
from _apps.app.libs.error_code import Success
from _apps.app.libs.auth_token import auth
from _apps.app.validators.forms_api_group import ApiGroupBaseForms, ApiGroupListForms
from _apps.app.controller.api_group_controller import ApiGroupController

api = RedPrint('api_group')


@api.route('/add', methods=['POST'])
@auth.login_required
def api_group_add():
    form = ApiGroupBaseForms().validate()
    if form.validate():
        ApiGroupController.api_group_add(
            group_name=form.group_name.data,
            prent_group_id=form.prent_group_id.data,
        )
        return Success(data='添加成功')


@api.route('/update', methods=['POST'])
@auth.login_required
def api_group_update():
    form = ApiGroupBaseForms().validate()
    if form.validate():
        ApiGroupController.api_group_update(
            group_id=form.id.data,
            group_name=form.group_name.data,
            prent_group_id=form.prent_group_id.data,
        )
        return Success(msg='修改成功')


@api.route('/delete', methods=['POST'])
@auth.login_required
def api_group_delete():
    service_id = request.json.get('id', None)
    ApiGroupController.api_group_delete(service_id)
    return Success(msg='删除成功')


@api.route('/list', methods=['POST'])
@auth.login_required
def api_group_list():
    form = ApiGroupListForms().validate()
    if form.validate():
        _api_group_list = ApiGroup.query.filter_by(prent_group_id=form.prent_group_id.data).all()
        # 添加临时字段
        _api_group_list = list(map(lambda x: {**dict(x), **{'is_api': False}}, _api_group_list))
        # 组合接口返回
        _api_list = Api.query.filter_by(api_group_id=form.prent_group_id.data).all()
        # 添加临时字段
        _api_list = list(map(lambda x: {**dict(x), **{'is_api': True}}, _api_list))

        _list = _api_group_list + list(_api_list)
        return Success(data=_list)
