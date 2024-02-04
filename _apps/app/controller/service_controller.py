#!/usr/bin/env python
# -*- coding: utf-8 -*-

# @Author  : linlvfei2008@126.com
# @Time    : 2021/12/7 14:25
# @Site    : https://gitee.com/chunhuayuyun
# @File    ：service_controller.py
from _apps.app.model.service import Service
from _apps.app.libs.base_model import db
from _apps.app.libs.error_code import Fail


class ServiceController:

    @staticmethod
    def add_service(service_name, service_alias, status, **kwargs):
        service = Service()
        with db.auto_commit():
            service.service_name = service_name
            service.service_alias = service_alias
            service.status = status
            service.remark = kwargs.get('remark', None)
            service.tags = kwargs.get('tags', None)
            db.session.add(service)

    @staticmethod
    def update_service(service_id, service_name, service_alias, status, **kwargs):
        service = Service()
        service = service.query.filter_by(id=service_id).first()
        if service:
            with db.auto_commit():
                service.service_name = service_name
                service.service_alias = service_alias
                service.status = status
                service.remark = kwargs.get('remark', None)
                service.tags = kwargs.get('tags', None)
        else:
            return Fail(data='id不存在')

    @staticmethod
    def del_service(ident):
        service = Service()
        service = service.query.filter_by(id=ident).first_or_404()
        with db.auto_commit():
            service.delete()
