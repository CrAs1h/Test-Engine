#!/usr/bin/env python
# -*- coding: utf-8 -*-

# @Author  : linlvfei2008@126.com
# @Time    : 2022/1/6 16:34
# @Site    : https://gitee.com/chunhuayuyun
# @File    ：forms_user.py
from wtforms import StringField
from wtforms.validators import DataRequired, length

from _apps.app.libs.forms import BaseForm as Form
from wtforms import validators


class UserForm(Form):
    print(Form.data)
    login_username = StringField(validators=[DataRequired(), length(min=5, max=50)])
    password = StringField(validators=[DataRequired(), length(min=5, max=50)])

    # @staticmethod
    # def validate_status(value):
    #     try:
    #         status = Status(value.data)
    #     except ValueError as e:
    #         raise e


class UserRegisterForm(UserForm):
    nickname = StringField(validators=[validators.Optional(), length(min=1, max=50)])
    email = StringField(validators=[validators.Optional(), length(min=1, max=50)])
    head_img = StringField(validators=[validators.Optional(), length(min=10, max=50)])


class UserDeleteForm(UserForm):
    pass


class UserUpdateForm(Form):
    nickname = StringField(validators=[validators.Optional(), length(min=1, max=50)])
    email = StringField(validators=[validators.Optional(), length(min=1, max=50)])
    head_img = StringField(validators=[validators.Optional(), length(min=10, max=50)])


class UserUpdatePassWordForm(Form):
    new_password = StringField(validators=[DataRequired(), length(min=5, max=50)])


class UserLoginForm(UserForm):
    pass
