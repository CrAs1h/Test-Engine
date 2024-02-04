#!/usr/bin/env python
# -*- coding: utf-8 -*-

# @Author  : linlvfei2008@126.com
# @Time    : 2022/7/26 16:04
# @Site    : https://gitee.com/chunhuayuyun
# @File    ：mock_api_controller.py
from _apps.app.model.mock_api_record import MockApiRecord
from _apps.app.libs.base_model import db


class MockApiRecordController:
    @staticmethod
    def add_mock_api_record(request_api_name, request_url, request_method, request_params, response_data, response_code,
                            response_source):
        mock_api_record = MockApiRecord()
        with db.auto_commit():
            mock_api_record.request_api_name = request_api_name
            mock_api_record.request_url = MockApiRecordController.url_utils(request_url)
            mock_api_record.request_method = str(request_method).upper()
            mock_api_record.request_params = request_params
            mock_api_record.response_data = response_data
            mock_api_record.response_source = response_source
            mock_api_record.response_code = response_code
            db.session.add(mock_api_record)

    @staticmethod
    def url_utils(url):
        # 存入的时候去除第一个斜杠
        if str(url)[0:1] == '/':
            return url[1:]
        else:
            return url
