#!/usr/bin/env python
# -*- coding: utf-8 -*-

# @Author  : linlvfei2008@126.com
# @Time    : 2021/12/7 16:04
# @Site    : https://gitee.com/chunhuayuyun
# @File    ：api_controller.py
from _apps.app.model.api import Api
from _apps.app.libs.base_model import db
from _apps.app.libs.error_code import Fail


class ApiController:
    @staticmethod
    def add_api(api_name, method, url, params, status, api_group_id, **kwargs):
        api = Api()
        with db.auto_commit():
            api.api_name = api_name
            api.method = str(method).upper()
            api.url = url
            api.params = params
            api.status = status
            api.api_group_id = api_group_id
            api.service_id = kwargs.get('service_id')
            api.params_examples = kwargs.get('params_examples')
            api.response_examples = kwargs.get('response_examples')
            api.remark = kwargs.get('remark')
            api.tags = kwargs.get('tags')
            db.session.add(api)

    @staticmethod
    def api_update(api_id, api_name, method, url, params, status, **kwargs):
        api = Api()
        api = api.query.filter_by(id=api_id).first()
        if api:
            with db.auto_commit():
                api.api_name = api_name
                api.method = str(method).upper()
                api.url = url
                api.params = params
                api.status = status
                api.service_id = kwargs.get('service_id', None)
                api.params_examples = kwargs.get('params_examples', None)
                api.response_examples = kwargs.get('response_examples', None)
                api.remark = kwargs.get('remark', None)
                api.tags = kwargs.get('tags', None)
        else:
            return Fail(data='id不存在')

    @staticmethod
    def api_delete(api_id):
        api = Api()
        api = api.query.filter_by(id=api_id).first_or_404()
        with db.auto_commit():
            api.delete()
