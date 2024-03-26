#!/usr/bin/env python
# -*- coding: utf-8 -*-
# @Author: linlvfei2008@126.com
# @Date: 2024/3/21  10:56
# @Describe:
def assert_only(assert_data: list):
    """
    只允许存在一条记录
    :param assert_data:
    :return:
    """
    if len(assert_data) == 1:
        return True
    else:
        return False


def assert_null(assert_data: list):
    """
    判断没这条记录
    :param assert_data:
    :return:
    """
    if len(assert_data) == 0:
        return True
    else:
        return False
