#!/usr/bin/env python
# -*- coding: utf-8 -*-

# @Author  : linlvfei2008@126.com
# @Time    : 2022/3/4 15:20
# @File    ：forms_service
from wtforms import StringField
from wtforms.validators import DataRequired, length, Optional

from _apps.app.libs.forms import BaseForm as Form


class ServiceBaseForms(Form):
    service_name = StringField(validators=[DataRequired(), length(min=1, max=50)])
    service_alias = StringField(validators=[DataRequired(), length(min=1, max=50)])
    status = StringField()
    remark = StringField(validators=[Optional(), length(min=1, max=50)])
    tags = StringField(validators=[Optional(), length(min=1, max=50)])