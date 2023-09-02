#!/usr/bin/env python
# -*- coding: utf-8 -*-
import os


def del_file(path):
    """删除目录下的文件"""
    list_path = os.listdir(path)
    for i in list_path:
        c_path = os.path.join(path, i)
        if os.path.isdir(c_path):
            del_file(c_path)
        else:
            os.remove(c_path)


def del_one_file(path):
    """
    删除文件，如果找不到自动跳过
    :param path:
    :return:
    """
    try:
        os.remove(path)
    except FileNotFoundError:
        pass
