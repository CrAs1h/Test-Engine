#!/usr/bin/env python
# -*- coding: utf-8 -*-

# @Author  : linlvfei2008@126.com
# @Time    : 2022/2/23 16:40
# @File    ：forms_case
from wtforms import StringField
from wtforms.validators import DataRequired

from _apps.app.libs.forms import BaseForm as Form


class CaseBaseForms(Form):
    pass


class CaseInfoForms(Form):
    path = StringField(validators=[DataRequired()])
