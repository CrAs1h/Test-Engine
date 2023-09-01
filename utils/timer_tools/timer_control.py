#!/usr/bin/env python
# -*- coding: utf-8 -*-
import time
from typing import Text
from datetime import datetime


def count_milliseconds():
    """
    计算时间
    :return:
    """
    access_start = datetime.now()
    access_end = datetime.now()
    access_delta = (access_end - access_start).seconds * 1000
    return access_delta


def timestamp_conversion(time_str: Text) -> int:
    """
    时间戳转换，将日期格式转换成时间戳
    :param time_str: 时间
    :return:
    """

    try:
        datetime_format = datetime.strptime(str(time_str), "%Y-%m-%d %H:%M:%S")
        timestamp = int(
            time.mktime(datetime_format.timetuple()) * 1000.0
            + datetime_format.microsecond / 1000.0
        )
        return timestamp
    except ValueError as exc:
        raise ValueError('日期格式错误, 需要传入得格式为 "%Y-%m-%d %H:%M:%S" ') from exc


def time_conversion(time_num: int):
    """
    时间戳转换成日期
    :param time_num:
    :return:
    """
    if isinstance(time_num, int):
        time_stamp = float(time_num / 1000)
        time_array = time.localtime(time_stamp)
        other_style_time = time.strftime("%Y-%m-%d %H:%M:%S", time_array)
        return other_style_time


def get_current_datetime(time_type='s'):
    """
    :param: time_type s:年-月-日 时:分:秒  m:年-月-日 时:分   D:年-月-日  M:年-月 Y:年
    :return: string 类型时间
    """
    date_tuple = time.localtime()  # 将时间戳生成时间元组
    if time_type == 's':
        date = time.strftime("%Y-%m-%d %H:%M:%S", date_tuple)
    elif time_type == 'm':
        date = time.strftime("%Y-%m-%d %H:%M", date_tuple)
    elif time_type == 'D':
        date = time.strftime("%Y-%m-%d", date_tuple)
    elif time_type == 'M':
        date = time.strftime("%Y-%m", date_tuple)
    elif time_type == 'Y':
        date = time.strftime("%Y", date_tuple)
    else:
        raise ValueError('输入的类型错误，注意区分大小写！')
    return date


def now_time():
    """
    获取当前时间, 日期格式: 2021-12-11 12:39:25
    :return:
    """
    localtime = time.strftime("%Y-%m-%d %H:%M:%S", time.localtime())
    return localtime


def now_time_day():
    """
    获取当前时间, 日期格式: 2021-12-11
    :return:
    """
    localtime = time.strftime("%Y-%m-%d", time.localtime())
    return localtime


def get_time_for_min(minute: int) -> int:
    """
    获取几分钟后的时间戳
    @param minute: 分钟
    @return: N分钟后的时间戳
    """
    return int(time.time() + 60 * minute) * 1000


def get_now_time() -> int:
    """
    获取当前时间戳, 整形
    @return: 当前时间戳
    """
    return int(time.time()) * 1000
