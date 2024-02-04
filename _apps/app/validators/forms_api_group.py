#!/usr/bin/env python
# -*- coding: utf-8 -*-

# @Author  : linlvfei2008@126.com
# @Time    : 2022/2/23 16:40
# @File    ：forms_api
from wtforms import StringField, IntegerField
from wtforms.validators import DataRequired, length, Optional

from _apps.app.libs.forms import BaseForm as Form


class ApiGroupBaseForms(Form):
    group_name = StringField(validators=[DataRequired(), length(min=1, max=10)])
    prent_group_id = IntegerField(validators=[Optional()])


class ApiGroupListForms(Form):
    prent_group_id = IntegerField(validators=[Optional()])
