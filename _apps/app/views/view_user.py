#!/usr/bin/env python
# -*- coding: utf-8 -*-

# @Author  : linlvfei2008@126.com
# @Time    : 2022/1/5 17:35
# @Site    : https://gitee.com/chunhuayuyun
# @File    ：user.py
from flask import request, g

from _apps.app.libs.red_print import RedPrint
from _apps.app.libs.error_code import Success, Fail
from _apps.app.libs.auth_token import auth
from _apps.app.validators.forms_user import UserRegisterForm, UserUpdateForm, UserUpdatePassWordForm

from _apps.app.controller.user_controller import UserController
from _apps.app.model.user import User

api = RedPrint('user')


@api.route('/register', methods=['POST'])
def user_register():
    form = UserRegisterForm().validate()

    if form.validate():
        if User.query.filter_by(login_username=form.login_username.data).first():
            return Fail(data='用户已存在')
        UserController.add_user(
            nickname=form.nickname.data,
            login_username=form.login_username.data,
            password=form.password.data,
            email=form.email.data,
            head_img=form.head_img.data
        )
        return Success(data='注册成功')


@api.route('/update', methods=['POST'])
@auth.login_required
def user_update():
    form = UserUpdateForm().validate()
    if form.validate():
        UserController.update_user(
            user_id=g.user_id,
            nickname=form.nickname.data,
            email=form.email.data,
            head_img=form.head_img.data
        )
        return Success(msg='修改用户信息成功')


@api.route('/delete', methods=['POST'])
@auth.login_required
def user_delete():
    user_id = request.json.get('user_id', None)
    UserController.del_user(user_id)
    return Success(msg='删除成功')


@api.route('/user_info', methods=['GET'])
@auth.login_required
def user_info():
    _user_info = User.query.filter_by(id=g.user_id).first()
    return Success(data=_user_info)


@api.route('/update_password', methods=['POST'])
@auth.login_required
def update_password():
    form = UserUpdatePassWordForm().validate()
    UserController.update_password(ident=g.user_id, new_password=form.new_password.data)
    return Success(data='修改密码成功')


@api.route('/list', methods=['GET'])
@auth.login_required
def user_list():
    _user_list = User.query.filter_by().all()
    return Success(data=_user_list)
