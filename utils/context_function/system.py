#!/usr/bin/env python
# -*- coding: utf-8 -*-
# @Author: linlvfei2008@126.com
# @Date: 2023/9/2  22:51
# @Describe:
class SystemUtils:
    @classmethod
    def host(cls) -> str:
        from utils import config
        """ 获取接口域名 """
        return config.host

    @classmethod
    def app_host(cls) -> str:
        from utils import config
        """获取app的host"""
        return config.app_host

    @classmethod
    def get_language(cls) -> str:
        from utils import config
        """ 获取当前设置的语言 """
        return config.language
