#!/usr/bin/env python
# -*- coding: utf-8 -*-

# @Time    : 2022/1/5 17:50
# @File    ：red_print.py


class RedPrint:
    """
    重写Blue print 的两个方法
    """
    def __init__(self, name):
        # name 用于前置路由
        self.name = name
        self.mound = []

    def route(self, rule, **options):
        def decorator(f):
            self.mound.append((f, rule, options))
            return f
        return decorator

    def register(self, blue_print, url_prefix=None):
        if url_prefix is None:
            # 用于前置路由
            url_prefix = '/' + self.name

        for f, rule, options in self.mound:
            endpoint = options.pop("endpoint", None)
            blue_print.add_url_rule(str(url_prefix) + rule, endpoint, f, **options)
