#!/usr/bin/env python
# -*- coding: utf-8 -*-
# @Author: linlvfei2008@126.com
# @Date: 2023/9/2  22:11
# @Describe:
import time
import datetime
from datetime import date, timedelta, datetime
from typing import Text


class TimeUtils:

    @staticmethod
    def calculate_datetime(before_time, days=0, hours=0, minutes=0, seconds=0):
        """
        计算几天后的日期
        :param: before_time
        :param: to_day 几天后或几天前的时间，传入 整数
        :return: string 类型时间
        """
        d = (before_time + timedelta(
            days=days, hours=hours, minutes=minutes, seconds=seconds)
             ).strftime("%Y-%m-%d %H:%M:%S")
        return d

    @staticmethod
    def calculate_later_datetime(weeks=0, days=0, hours=0, minutes=0, seconds=0) -> str:
        """
        计算未来 的时间
        :param weeks:
        :param days:
        :param hours:
        :param minutes:
        :param seconds:
        :return:
        """
        d = (datetime.now() + timedelta(
            weeks=weeks, days=days, hours=hours, minutes=minutes, seconds=seconds)
             ).strftime("%Y-%m-%d %H:%M:%S")
        return d

    @staticmethod
    def calculate_datetime_dt(weeks=0, days=0, hours=0, minutes=0, seconds=0) -> datetime:
        """
        计算时间
        :param weeks:
        :param days:
        :param hours:
        :param minutes:
        :param seconds:
        :return:
        """
        d = (datetime.now() + timedelta(
            weeks=weeks, days=days, hours=hours, minutes=minutes, seconds=seconds)
             )
        return d

    @classmethod
    def count_milliseconds(cls):
        """
        计算时间
        :return:
        """
        access_start = datetime.now()
        access_end = datetime.now()
        access_delta = (access_end - access_start).seconds * 1000
        return access_delta

    @classmethod
    def timestamp_conversion(cls, time_str: Text) -> int:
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

    @classmethod
    def time_conversion(cls, time_num: int):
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

    @classmethod
    def get_current_datetime(cls, time_type='s') -> str:
        """
        :param: time_type s:年-月-日 时:分:秒  m:年-月-日 时:分   D:年-月-日  M:年-月 Y:年
        :return: string 类型时间
        """
        date_tuple = time.localtime()  # 将时间戳生成时间元组
        if time_type == 's':
            d = time.strftime("%Y-%m-%d %H:%M:%S", date_tuple)
        elif time_type == 'm':
            d = time.strftime("%Y-%m-%d %H:%M", date_tuple)
        elif time_type == 'h':
            d = time.strftime("%Y-%m-%d %H", date_tuple)
        elif time_type == 'D':
            d = time.strftime("%Y-%m-%d", date_tuple)
        elif time_type == 'M':
            d = time.strftime("%Y-%m", date_tuple)
        elif time_type == 'Y':
            d = time.strftime("%Y", date_tuple)
        else:
            raise ValueError('输入的类型错误，注意区分大小写！')
        return d

    @classmethod
    def now_time(cls):
        """
        获取当前时间, 日期格式: 2021-12-11 12:39:25
        :return:
        """
        localtime = time.strftime("%Y-%m-%d %H:%M:%S", time.localtime())
        return localtime

    @classmethod
    def now_time_day(cls):
        """
        获取当前时间, 日期格式: 2021-12-11
        :return:
        """
        localtime = time.strftime("%Y-%m-%d", time.localtime())
        return localtime

    @classmethod
    def get_time_for_min(cls, minute: int) -> int:
        """
        获取几分钟后的时间戳
        @param minute: 分钟
        @return: N分钟后的时间戳
        """
        return int(time.time() + 60 * minute) * 1000

    @classmethod
    def get_now_time(cls) -> int:
        """
        获取当前时间戳, 整形
        @return: 当前时间戳
        """
        return int(time.time()) * 1000

    @classmethod
    def get_time(cls) -> str:
        """
        :return:计算当前时间
        """
        now_time = datetime.now().strftime('%Y-%m-%d %H:%M:%S')
        return now_time

    @classmethod
    def today_date(cls):
        """获取今日0点整时间"""
        _today = date.today().strftime("%Y-%m-%d") + " 00:00:00"
        return str(_today)

    @classmethod
    def time_after_week(cls):
        """获取一周后12点整的时间"""
        _time_after_week = (date.today() + timedelta(days=+6)).strftime("%Y-%m-%d") + " 00:00:00"
        return _time_after_week

    # todo 加入一个类，专门生成不同格式的时间


if __name__ == '__main__':
    # flat_time = TimeUtils().now_time()
    # datetime.now()
    # print(flat_time)
    # print(TimeUtils().calculate_datetime(datetime.now(), minutes=1))
    t = TimeUtils()
    a = t.get_current_datetime('s')
    print(a)
    print(t.calculate_later_datetime(days=-7)[:11] + '00:00:00')
    print(t.time_conversion(1701835200000))
    print(TimeUtils.get_current_datetime('D'))
    print(t.calculate_later_datetime(days=-8)[:11])
