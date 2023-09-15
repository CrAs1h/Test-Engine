# _*_ coding: utf-8 _*_
# Time:     2023/9/15 15:03
# Author:   Otter.Lin
# Describe:
import os.path

from utils.read_files_tools.yaml_control import GetYamlData
from common.setting import root_path

path = os.path.join(root_path(), 'common', 'user.yaml')


def get_user_list():
    return GetYamlData(path).get_yaml_data()


def get_user_ids():
    user_list = GetYamlData(path).get_yaml_data()
    return [key for key in user_list]
