#!/usr/bin/env python
# -*- coding: utf-8 -*-
# @Author: linlvfei2008@126.com
# @Date: 2023/7/4  2:57
# @Describe:
import os

from _apps.app.libs.base_model import db
from _apps.app.libs.error_code import Fail
from _apps.base.utils import test_case_path
from utils.read_files_tools.yaml_control import GetYamlData


class CaseController:

    @staticmethod
    def get_list():
        case_list = CaseController.show_files(test_case_path)
        return case_list

    @staticmethod
    def show_files(path, data=None):
        """
        遍历当前目录所有yaml文件及文件夹
        :param path:
        :param data:
        :return:
        """
        if data is None:
            data = []
        file_list = os.listdir(path)
        # 准备循环判断每个元素是否是文件夹还是文件，是文件的话，把名称传入list，是文件夹的话，递归
        for file in file_list:
            # 利用os.path.join()方法取得路径全名，并存入cur_path变量，否则每次只能遍历一层目录
            cur_path = os.path.join(path, file)
            # 判断是否是文件夹
            if os.path.isdir(cur_path):
                trans_dict = dict()
                trans_dict['name'] = file
                trans_dict['path'] = os.path.join(path, file)
                trans_dict['isfile'] = False
                trans_dict['children'] = CaseController.show_files(cur_path)
                data.append(trans_dict)
            else:
                if file.endswith('.yaml'):
                    trans_dict = dict()
                    trans_dict['name'] = file
                    trans_dict['path'] = os.path.join(path, file)
                    trans_dict['isfile'] = True
                    trans_dict['children'] = list()
                    data.append(trans_dict)
        return data

    def get_case_info(self, path):
        """
        :param path:
        :return:
        """
        from copy import copy
        case_data = GetYamlData(path).get_yaml_data()
        case_number = 0
        # 使用深拷贝复制对象值，而不是引用
        change_case_data = copy(case_data)
        for key, value in case_data.items():
            if key == "case_common":
                pass
            else:
                case_number += 1
                t = value
                t['id'] = key
                change_case_data.pop(key)
                change_case_data['case_%s' % case_number] = t

                for item in t:
                    # 自动运行默认为是
                    if str(item) == 'is_run':
                        t[str(item)] = True
                    # data \ headers 参数为空的情况
                    if item in ['data', 'headers']:
                        if t[str(item)]:
                            t[str(item)] = self.change_key_value_to_list(t[str(item)])
                        else:
                            t[str(item)] = []
        return change_case_data

    @staticmethod
    def change_key_value_to_list(before_data) -> list:
        """
        :param before_data:
        :return:
        """
        data = list()
        for key, value in before_data.items():
            t = dict()
            t['key'] = key
            t['value'] = value
            data.append(t)
        return data

    @staticmethod
    def get_all_value_method() -> list:
        """
        返回测试用例可用函数
        :return:
        """
        import types
        from test_engine.utils.read_files_tools.regular_control import Context
        all_method_list = list()
        t = Context.__dict__
        for key, value in t.items():
            if isinstance(value, types.FunctionType) and key != '__init__':
                all_method_list.append("${{%s()}}" % key)
        return all_method_list


if __name__ == '__main__':
    a = CaseController()
    # from demjson import decode, encode
    #
    # # print(CaseController.change_key_value_to_list())
    # a = CaseController().get_case_info(
    #     "C:\\Users\\win10\\PycharmProjects\\ez_test\\test_engine\\test_data\\member\\pay_password.yaml")
    # print(encode(a))
    print(a.get_all_value_method())
