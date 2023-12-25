#!/usr/bin/env python
# -*- coding: utf-8 -*-

# @Author  : linlvfei2008@126.com
# @Time    : 2022/1/5 17:35
# @File    ：__init__.py
from flask import Blueprint
from app.views import view_user, view_token, view_setting, view_service, view_tags, view_api, view_api_group
from app.views import view_mock_api, view_mock_api_record
from app.views import view_case


def create_blueprint():
    """
    注册USER下面的路由
    :return:
    """
    bp = Blueprint('', __name__)
    view_user.api.register(bp)
    view_token.api.register(bp)
    view_setting.api.register(bp)
    view_service.api.register(bp)
    view_tags.api.register(bp)
    view_api.api.register(bp)
    view_api_group.api.register(bp)

    view_case.api.register(bp)

    view_mock_api.api.register(bp)
    view_mock_api_record.api.register(bp)

    return bp
