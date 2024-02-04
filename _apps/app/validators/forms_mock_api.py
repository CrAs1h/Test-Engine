#!/usr/bin/env python
# -*- coding: utf-8 -*-

# @Author  : linlvfei2008@126.com
# @Time    : 2022/2/23 16:40
# @File    ：forms_api
from wtforms import StringField, IntegerField
from wtforms.validators import DataRequired, length, regexp, Optional

from _apps.app.libs.forms import BaseForm as Form


class MockApiBaseForms(Form):
    api_name = StringField(validators=[DataRequired(), length(min=1, max=50)])
    url = StringField(validators=[DataRequired()])
    method = StringField(validators=[DataRequired(), length(min=1, max=50)])
    service_id = IntegerField(validators=[Optional()])
    params_examples = StringField(validators=[Optional()])
    response_examples = StringField(validators=[Optional()])
    status = IntegerField(validators=[Optional()])
    remark = StringField(validators=[Optional()])


class MockApiListForms(Form):
    service_id = IntegerField(validators=[Optional(), length(min=1, max=50)])
    status = IntegerField(validators=[Optional()])


class MockApiUpdate(MockApiBaseForms):
    id = IntegerField(validators=[DataRequired()])
