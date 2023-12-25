#!/usr/bin/env python
# -*- coding: utf-8 -*-

# @Author  : linlvfei2008@126.com
# @Time    : 2022/8/5 16:38
# @File    ：view_mock_api_record
from flask import request
from sqlalchemy import and_, desc

from app.libs.red_print import RedPrint
from app.libs.error_code import Success
from app.libs.auth_token import auth
from app.controller.mock_api_record_controller import MockApiRecordController
from app.validators.forms_mock_api_record import MockApiRecordListForms
from app.model.mock_api_record import MockApiRecord

api = RedPrint('mock_api_record')


@api.route('/list', methods=['GET'])
@auth.login_required
def mock_api_record_list():
    form = MockApiRecordListForms().validate()
    if form.validate():
        _mock_api_record_list = MockApiRecord.query.filter_by().order_by(desc('id')).all()
        return Success(data=_mock_api_record_list)
