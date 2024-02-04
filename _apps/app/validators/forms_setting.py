#!/usr/bin/env python
# -*- coding: utf-8 -*-

# @Author  : linlvfei2008@126.com
# @Time    : 2022/1/6 16:34
# @File    ：forms_setting
from wtforms import StringField, IntegerField
from wtforms.validators import DataRequired, length

from _apps.app.libs.forms import BaseForm as Form


class SettingForm(Form):
    setting_name = StringField(validators=[DataRequired(), length(min=1, max=50)])
    setting_key = StringField(validators=[DataRequired(), length(min=1, max=50)])
    setting_value = StringField(validators=[DataRequired(), length(min=5, max=50)])


class SettingUpdateForm(SettingForm):
    id = IntegerField(validators=[DataRequired()])
    status = IntegerField(validators=[DataRequired()])


class SettingInfoForm(Form):
    id = IntegerField(validators=[DataRequired()])
