#!/usr/bin/env python
# -*- coding: utf-8 -*-
# @Author: linlvfei2008@126.com
# @Date: 2023/7/4  2:57
# @Describe:
from flask import request

from _apps.app.libs.red_print import RedPrint
from _apps.app.libs.error_code import Success
from _apps.app.libs.auth_token import auth
from _apps.app.validators.forms_case import CaseBaseForms, CaseInfoForms
from _apps.app.controller.case_controller import CaseController

api = RedPrint('case')


@api.route('/list', methods=['GET'])
@auth.login_required
def get_test_case_list():
    form = CaseBaseForms().validate()
    if form.validate():
        _list = CaseController.get_list()
        return Success(data=_list)


@api.route('/info', methods=['POST'])
@auth.login_required
def get_test_case_info():
    form = CaseInfoForms().validate()
    if form.validate():
        data = CaseController().get_case_info(form.path.data)
        return Success(data=data)


@api.route('/value_method', methods=['GET'])
@auth.login_required
def get_test_case_value_method():
    form = CaseBaseForms().validate()
    if form.validate():
        data = CaseController().get_all_value_method()
        return Success(data=data)
