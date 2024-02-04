#!/usr/bin/env python
# -*- coding: utf-8 -*-

# @Author   : linlvfei2008@126.com
# @Time     :2022/1/15  23:46 
# @File     ：view_service.PY
# @Site     : https://gitee.com/chunhuayuyun
from sqlalchemy import and_
from flask import request

from _apps.app.libs.red_print import RedPrint
from _apps.app.libs.error_code import Success, Fail
from _apps.app.libs.auth_token import auth
from _apps.app.model.service import Service
from _apps.app.validators.forms_service import ServiceBaseForms
from _apps.app.controller.service_controller import ServiceController

api = RedPrint('service')


@api.route('/add', methods=['POST'])
@auth.login_required
def add_service():
    form = ServiceBaseForms().validate()

    if form.validate():
        if Service.query.filter(
                and_(
                    Service.service_name == form.service_name.data,
                    Service.service_alias == form.service_alias.data
                )
        ).first():
            return Fail(data='已有相同服务')

        ServiceController.add_service(
                service_name=form.service_name.data,
                service_alias=form.service_alias.data,
                status=form.status.data,
                remark=form.remark.data,
                tags=form.tags.data
        )
        return Success(msg='添加服务成功')


@api.route('/update', methods=['POST'])
@auth.login_required
def update_service():
    form = ServiceBaseForms().validate()
    if form.validate():
        ServiceController.update_service(
            service_id=form.id.data,
            service_name=form.service_name.data,
            service_alias=form.service_alias.data,
            status=form.status.data,
            remark=form.remark.data,
            tags=form.tags.data
        )
        return Success(msg='修改服务成功')


@api.route('/delete', methods=['POST'])
@auth.login_required
def service_delete():
    service_id = request.json.get('id', None)
    ServiceController.del_service(service_id)
    return Success(msg='删除成功')


@api.route('/list', methods=['GET'])
@auth.login_required
def service_list():
    _service_list = Service.query.filter_by().all()
    return Success(data=_service_list)
