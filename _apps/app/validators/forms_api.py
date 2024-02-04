#!/usr/bin/env python
# -*- coding: utf-8 -*-

# @Author  : linlvfei2008@126.com
# @Time    : 2022/2/23 16:40
# @File    ：forms_api
from wtforms import StringField, IntegerField
from wtforms.validators import DataRequired, length, regexp, Optional

from _apps.app.libs.forms import BaseForm as Form


class ApiBaseForms(Form):
    api_name = StringField(validators=[DataRequired(), length(min=1, max=50)])
    method = StringField(validators=[DataRequired(), length(min=1, max=50)])
    url = StringField(validators=[Optional()])
    api_group_id = IntegerField(validators=[DataRequired()])
    service_id = IntegerField(validators=[Optional(), length(min=1, max=50)])
    params = StringField(validators=[Optional()])
    params_examples = StringField(validators=[Optional()])
    response_examples = StringField(validators=[Optional()])
    # status = IntegerField(validators=[regexp(r'[1-2]\*', message='类型不正确')])
    status = IntegerField(validators=[DataRequired()])
    remark = StringField(validators=[Optional()])
    tags = StringField(validators=[Optional()])


class ApiListForms(Form):

    api_group_id = IntegerField(validators=[DataRequired()])
