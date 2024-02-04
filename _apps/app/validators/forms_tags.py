#!/usr/bin/env python
# -*- coding: utf-8 -*-

# @Author  : linlvfei2008@126.com
# @Time    : 2022/2/23 16:40
# @File    ：forms_tags
from wtforms import StringField
from wtforms.validators import DataRequired, length, regexp, Optional

from _apps.app.libs.forms import BaseForm as Form


class TagForms(Form):
    tag_name = StringField(validators=[DataRequired(), length(min=1, max=50)])
    tag_alias = StringField(validators=[DataRequired(), length(min=1, max=50)])
    tag_type = StringField(validators=[regexp(r'[1-2]\d*', message='类型不正确')])
    remark = StringField(validators=[Optional(), length(min=1, max=50)])
    status = StringField()


class TagUpdateForms(TagForms):
    id = StringField(validators=[DataRequired(), length(min=1, max=50)])
