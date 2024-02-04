#!/usr/bin/env python
# -*- coding: utf-8 -*-

# @Author  : linlvfei2008@126.com
# @Time    : 2021/12/7 13:55
# @Site    : https://gitee.com/chunhuayuyun
# @File    ：user_controller.py
from _apps.app.model.user import User, UserStatus
from _apps.app.libs.base_model import db


class UserController:

    @staticmethod
    def add_user(login_username, password, **kwargs):
        """
        新增用户
        :param login_username:
        :param password:
        :param kwargs:
        :return:
        """
        user = User()
        with db.auto_commit():
            user.nickname = kwargs.get('nickname', None)
            user.login_username = login_username
            user.password = password
            user.email = kwargs.get('email', None)
            user.head_img = kwargs.get('head_img', None)
            # 接口注册全部按照普通用户处理，其他身份走内部方法
            user.scope = UserStatus.USER_SCOPE_USER.value
            user.status = UserStatus.USER_STATUS_ENABLE.value
            db.session.add(user)

    @staticmethod
    def del_user(user_id):
        """
        删除用户
        :param user_id:
        :return:
        """
        user = User()
        user = user.query.filter_by(id=user_id).first()
        with db.auto_commit():
            user.delete()

    @staticmethod
    def update_user(user_id, **kwargs):
        """
        修改用户信息
        :param user_id:
        :param kwargs:
        :return:
        """
        user = User()
        user = user.query.filter_by(id=user_id).first()
        with db.auto_commit():
            user.nickname = kwargs.get('nickname', None)
            user.email = kwargs.get('email', None)
            user.head_img = kwargs.get('head_img', None)

    @staticmethod
    def update_password(ident, **kwargs):
        """
        修改用户密码
        :param ident:
        :param kwargs:
        :return:
        """
        user = User()
        user = user.query.filter_by(id=ident).first()
        with db.auto_commit():
            user.password = kwargs.get('new_password', None)


class AddAdmin:
    @staticmethod
    def add_admin_user(login_username, password, **kwargs):
        """
        新增管理员用户
        :param login_username:
        :param password:
        :param kwargs:
        :return:
        """
        from _apps import app
        with app.app_context():
            user = User()
            with db.auto_commit():
                user.nickname = kwargs.get('nickname', None)
                user.login_username = login_username
                user.password = password
                user.email = kwargs.get('email', None)
                user.head_img = kwargs.get('head_img', None)
                user.scope = kwargs.get('scope', None)
                user.status = UserStatus.USER_STATUS_ENABLE.value
                db.session.add(user)
                print('添加成功！')


if __name__ == '__main__':
    test = AddAdmin()
    # 添加超级管理员
    test.add_admin_user(
        login_username='admin',
        password='admin',
        nickname='Admin',
        email='',
        head_img='',
        scope=UserStatus.USER_SCOPE_ADMIN.value
    )
