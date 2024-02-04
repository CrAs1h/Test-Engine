#!/usr/bin/env python
# -*- coding: utf-8 -*-

# @Author  : linlvfei2008@126.com
# @Time    : 2022/7/26 16:38
# @File    ：view_mock_api
from flask import request
from sqlalchemy import and_
from demjson import JSONDecodeError
from _apps.app.libs.red_print import RedPrint
from _apps.app.libs.error_code import Success, NotFound, APIException
from _apps.app.libs.auth_token import auth
from _apps.app.controller.mock_api_controller import MockApiController
from _apps.app.validators.forms_mock_api import MockApiBaseForms, MockApiListForms, MockApiUpdate
from _apps.app.model.mock_api import MockApi
from _apps.app.controller.mock_api_record_controller import MockApiRecordController

api = RedPrint('mock_api')


@api.route('/list', methods=['GET'])
@auth.login_required
def mock_api_list():
    form = MockApiListForms().validate()

    if form.validate():
        _api_list = MockApi.query.filter_by().all()
        # 添加临时字段
        _api_list = list(map(lambda x: {**dict(x), **{'is_api': True}}, _api_list))
        return Success(data=_api_list)


@api.route('/add_mock_api', methods=['POST'])
@auth.login_required
def mock_api_add():
    form = MockApiBaseForms().validate()

    if form.validate():
        try:
            MockApiController.add_api(
                api_name=form.api_name.data,
                url=form.url.data,
                method=form.method.data,
                service_id=form.service_id.data,
                params_examples=form.params_examples.data,
                response_examples=form.response_examples.data,
                status=form.status.data,
                remark=form.remark.data
            )
            return Success(data='Mock接口添加成功')
        except JSONDecodeError:
            return APIException(msg='JSON格式错误')


@api.route('/update_mock_api', methods=['POST'])
@auth.login_required
def mock_api_update():
    form = MockApiUpdate().validate()

    if form.validate():
        MockApiController.update_api(
            api_id=form.id.data,
            api_name=form.api_name.data,
            url=form.url.data,
            method=form.method.data,
            service_id=form.service_id.data,
            params_examples=form.params_examples.data,
            response_examples=form.response_examples.data,
            status=form.status.data,
            remark=form.remark.data
        )
        return Success(data='Mock修改成功')


@api.route('/<path:path>', methods=['GET', 'POST'])
def mock(path):
    mock_api_info = MockApi.query.filter(
        and_(
            MockApi.url == path,
            MockApi.method == request.method
        )
    ).first()

    if mock_api_info:
        MockApiRecordController.add_mock_api_record(
            request_api_name=mock_api_info.api_name,
            request_url=path,
            request_method=request.method,
            request_params=dict(request.values),
            response_data=mock_api_info.response_examples,
            response_code=200,
            # 请求来源
            response_source=request.environ.get('HTTP_X_REAL_IP', request.remote_addr)
        )
    else:
        MockApiRecordController.add_mock_api_record(
            request_api_name='无该接口',
            request_url=path,
            request_method=request.method,
            request_params=dict(request.values),
            response_data={},
            response_code=404,
            # 请求来源
            response_source=request.environ.get('HTTP_X_REAL_IP', request.remote_addr)
        )
        raise NotFound(msg='没有找到该Mock接口')

    return mock_api_info.response_examples
