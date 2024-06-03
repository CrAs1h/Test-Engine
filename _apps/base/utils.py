#!/usr/bin/env python
# -*- coding: utf-8 -*-

# @Author  : linlvfei2008@126.com
# @Time    : 2021/12/7 17:41
# @Site    : https://gitee.com/chunhuayuyun
# @File    ：free_trade_utils.py
import os

# 项目路径
project_path = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
# 测试用例路径
test_case_path = os.path.join(project_path, 'test_engine', 'test_data')


def json_to():
    data = [{
        "key_name": "username",
        "key_type": "Str",
        "is_required": True,
        "examples": "linlvfei",
        "child": [
            {
                "key_name": "username",
                "key_type": "Str",
                "is_required": True,
                "examples": "linlvfei"
            },
            {
                "key_name": "username",
                "key_type": "Str",
                "is_required": True,
                "examples": "linlvfei",
                "child": [
                    {

                    },
                    {},
                ]
            }
        ]
    },
        {
            "key_name": "username",
            "key_type": "Str",
            "is_required": True,
            "examples": "linlvfei",
        }
    ]
