#!/usr/bin/env python
# -*- coding: utf-8 -*-

# @Author  : linlvfei2008@126.com
# @Time    : 2022/2/28 17:12
# @File    ：view_api
from flask import request
from flasgger import swag_from

from _apps.app.model.api import Api
from _apps.app.libs.red_print import RedPrint
from _apps.app.libs.error_code import Success, Fail
from _apps.app.libs.auth_token import auth
from _apps.app.validators.forms_api import ApiBaseForms, ApiListForms
from _apps.app.controller.api_controller import ApiController

api = RedPrint('api')


@api.route('/add', methods=['POST'])
@auth.login_required
def api_add():
    """
    添加接口
    ---
    tags:
      - 接口管理
    parameters:
      - name: api_name
        in: get_api
        type: string
        required: true
        description: 接口名称
      - name: size
        in: query
        type: integer
        description: size of awesomeness
    responses:
      500:
        description: Error The language is not awesome!
      200:
        description: A language with its awesomeness
        schema:
          id: awesome
          properties:
            language:
              type: string
              description: The language name
              default: Lua
            features:
              type: array
              description: The awesomeness list
              items:
                type: string
              default: ["perfect", "simple", "lovely"]
    """
    form = ApiBaseForms().validate()

    if form.validate():
        if Api.query.filter_by(url=form.url.data).first():
            return Fail(data='已有相同接口')
        ApiController.add_api(
            api_name=form.api_name.data,
            method=form.method.data,
            url=form.url.data,
            service_id=form.service_id.data,
            api_group_id=form.api_group_id.data,
            params=form.params.data,
            params_examples=form.params_examples.data,
            response_examples=form.response_examples.data,
            tags=form.tags.data,
            status=form.status.data,
            remark=form.remark.data
        )
        return Success(data='接口添加成功')


@api.route('/update', methods=['POST'])
@auth.login_required
def api_update():
    form = ApiBaseForms().validate()
    if form.validate():
        ApiController.api_update(
            api_id=form.id.data,
            api_name=form.api_name.data,
            method=form.method.data,
            url=form.url.data,
            api_group_id=form.api_group_id.data,
            service_id=form.service_id.data,
            params=form.params.data,
            params_examples=form.params_examples.data,
            response_examples=form.response_examples.data,
            tags=form.tags.data,
            status=form.status.data,
            remark=form.remark.data
        )
        return Success(msg='修改接口成功')


@api.route('/delete', methods=['POST'])
@auth.login_required
def api_delete():
    api_id = request.json.get('id', None)
    ApiController.api_delete(api_id)
    return Success(msg='删除成功')


@api.route('/list', methods=['POST'])
@auth.login_required
def api_list():
    form = ApiListForms().validate()

    if form.validate():
        _api_list = Api.query.filter_by(prent_group_id=form.prent_group_id.data).all()
        return Success(data=_api_list)
