#!/usr/bin/env python
# -*- coding: utf-8 -*-

# @Author  : linlvfei2008@126.com
# @Time    : 2022/7/26 16:04
# @Site    : https://gitee.com/chunhuayuyun
# @File    ：mock_api_controller.py
from _apps.app.model.mock_api import MockApi
from _apps.app.libs.base_model import db
from demjson import decode, JSONDecodeError
from _apps.app.libs.error_code import APIException


class MockApiController:
    @staticmethod
    def add_api(service_id, api_name, url, method, params_examples, response_examples, status, **kwargs):
        mock_api = MockApi()
        with db.auto_commit():
            mock_api.service_id = service_id
            mock_api.api_name = api_name
            mock_api.url = MockApiController.url_utils(url)
            mock_api.method = str(method).upper()
            mock_api.params_examples = decode(params_examples)
            mock_api.response_examples = decode(response_examples)
            mock_api.status = status
            mock_api.remark = kwargs.get('remark', None)
            db.session.add(mock_api)

    @staticmethod
    def update_api(api_id, service_id, api_name, url, method, params_examples, response_examples, status, **kwargs):
        api = MockApi()
        api = api.query.filter_by(id=api_id).first()
        if api:
            with db.auto_commit():
                api.api_name = api_name
                api.method = str(method).upper()
                api.url = MockApiController.url_utils(url)
                api.status = status
                api.service_id = service_id
                api.params_examples = decode(params_examples)
                api.response_examples = decode(response_examples)
                api.remark = kwargs.get('remark', None)

    @staticmethod
    def url_utils(url):
        # 存入的时候去除第一个斜杠
        if str(url)[0:1] == '/':
            return url[1:]
        else:
            return url
