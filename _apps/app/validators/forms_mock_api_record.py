#!/usr/bin/env python
# -*- coding: utf-8 -*-

# @Author  : linlvfei2008@126.com
# @Time    : 2022/2/23 16:40
# @File    ：forms_api
from wtforms import StringField, IntegerField
from wtforms.validators import DataRequired, length, regexp, Optional

from _apps.app.libs.forms import BaseForm as Form


class MockApiRecordBaseForms(Form):
    request_url = StringField(validators=[DataRequired()])
    request_method = StringField(validators=[DataRequired(), length(min=1, max=50)])
    request_params = StringField(validators=[DataRequired()])
    params_examples = StringField(validators=[DataRequired()])
    response_data = StringField(validators=[DataRequired()])
    response_code = StringField(validators=[DataRequired()])
    response_source = StringField(validators=[DataRequired()])


class MockApiRecordListForms(Form):
    pass
