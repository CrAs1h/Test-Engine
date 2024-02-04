#!/usr/bin/env python
# -*- coding: utf-8 -*-

# @Author   : linlvfei2008@126.com
# @Time     :2022/1/15  23:39 
# @File     ：view_setting
from flask import request

from _apps.app.libs.red_print import RedPrint
from _apps.app.libs.error_code import Success
from _apps.app.libs.auth_token import auth
from _apps.app.validators.forms_setting import SettingForm, SettingUpdateForm, SettingInfoForm
from _apps.app.controller.setting_controller import SettingController
from _apps.app.model.setting import Setting

api = RedPrint('setting')


@api.route('/add', methods=['POST'])
@auth.login_required
def add_setting():
    form = SettingForm().validate()
    if form.validate():
        SettingController.add_setting(
            setting_name=form.setting_name.data,
            setting_key=form.setting_key.data,
            setting_value=form.setting_value.data
        )
        return Success(msg='添加配置成功')


@api.route('/update', methods=['POST'])
@auth.login_required
def update_setting():
    form = SettingUpdateForm().validate()
    if form.validate():
        SettingController.update_setting(
            setting_id=form.id.data,
            setting_name=form.setting_name.data,
            setting_key=form.setting_key.data,
            setting_value=form.setting_value.data,
            status=form.status.data
        )
        return Success(msg='修改配置成功')


@api.route('/delete', methods=['POST'])
@auth.login_required
def setting_delete():
    setting_id = request.json.get('id', None)
    SettingController.del_setting(setting_id)
    return Success(msg='删除成功')


@api.route('/info', methods=['GET'])
@auth.login_required
def setting_info():
    form = SettingInfoForm().validate()
    if form.validate():
        setting_id = request.json.get('id', None)
        _setting_info = Setting.query.filter_by(id=setting_id).first()
        return Success(data=_setting_info)


@api.route('/list', methods=['GET'])
@auth.login_required
def setting_list():
    _setting_list = Setting.query.filter_by().all()
    return Success(data=_setting_list)
