#!/usr/bin/env python
# -*- coding: utf-8 -*-
# @Author: linlvfei2008@126.com
# @Date: 2023/12/19  15:11
# @Describe:
from datetime import timedelta, datetime
from time import time, localtime, strftime, mktime

"""
时间工具类
"""


class TimeUtils:
    @staticmethod
    def _time_format(time_format: str = 's') -> str:
        """
        获取时间格式
        :param time_format:
        :return:
        """
        if time_format == 's':
            _format = "%Y-%m-%d %H:%M:%S"
        elif time_format == 'm':
            _format = "%Y-%m-%d %H:%M"
        elif time_format == 'h':
            _format = "%Y-%m-%d %H"
        elif time_format == 'D':
            _format = "%Y-%m-%d"
        elif time_format == 'M':
            _format = "%Y-%m"
        elif time_format == 'Y':
            _format = "%Y"
        else:
            raise ValueError('输入time_format错误，注意区分大小写，可选：s/m/h/D/M/Y')
        return _format

    @staticmethod
    def get_now_timestamp(time_type: int = 1) -> int:
        """
        获取 utf+8 的时间戳
        :param time_type: 1:不精确到毫秒 2：精确到毫秒
        :return: int 型的时间戳
        """
        if time_type == 1:
            return int(time())
        elif time_type == 2:
            return int(time() * 100)
        else:
            raise ValueError('time_type in (1,2)')

    @staticmethod
    def get_now_time(time_format: str = 's', time_type: str = 'str') -> (str, datetime):
        """
        获取当前时间，可选字符型或者日期型
        :param: time_format 时间格式，精确到哪个点，s/m/h/D/M/Y
        :param: time_type 时间类型，决定返回的时间格式 str，datatime，默认字符串
        :return: 返回两种可选类型： str / datatime , 如果是日期型，会清空后面的值 例如： 2023-01-01 00:00:00
        """
        # 将时间戳生成时间元组
        date_tuple = localtime()
        # 获取想要的格式
        _format = TimeUtils()._time_format(time_format)

        if time_type == 'str':
            d = strftime(_format, date_tuple)
        elif time_type == 'datetime':
            d = datetime.strptime(strftime(_format, date_tuple), _format)
        else:
            raise ValueError('输入time_type错误，可选：str / datatime')
        return d

    @staticmethod
    def calculate_time(_time: (datetime, None) = None, time_format: str = 's', time_type: str = 'str',
                       weeks=0, days=0, hours=0, minutes=0, seconds=0, microseconds=0, milliseconds=0
                       ) -> (str, datetime):
        """
        计算时间工具类
        :param _time: 需要计算的时间   或   (不传)当前时间
        :param time_format: 时间格式，精确到哪个点，s/m/h/D/M/Y
        :param time_type: 时间类型，决定返回的时间格式 str，datetime，默认字符串
        :param weeks:
        :param days:
        :param hours:
        :param minutes:
        :param seconds:
        :param microseconds:
        :param milliseconds:
        :return: 字符型的时间
        """
        # 获取想要的格式
        _format = TimeUtils()._time_format(time_format)

        if _time is None:
            _time = TimeUtils().get_now_time(time_type='datetime')
        d = (_time + timedelta(
            days=days,
            seconds=seconds,
            microseconds=microseconds,
            milliseconds=milliseconds,
            minutes=minutes,
            hours=hours,
            weeks=weeks
        )).strftime(_format)

        if time_type == 'str':
            return d
        elif time_type == 'datetime':
            return datetime.strptime(d, _format)
        else:
            raise ValueError('输入time_type错误，可选：str / datetime')

    @staticmethod
    def time_conversion(time_stamp: int):
        """
        时间戳转换成日期
        :param time_stamp:
        :return:
        """
        if len(str(time_stamp)) == 13:
            time_stamp = int(str(time_stamp)[:10])
        elif len(str(time_stamp)) == 10:
            time_stamp = time_stamp
        else:
            raise ValueError('时间戳的长度应该为10位或者 13位')
        time_array = localtime(time_stamp)
        other_style_time = strftime("%Y-%m-%d %H:%M:%S", time_array)
        return other_style_time

    @staticmethod
    def timestamp_convert(_time: (str, datetime), time_type: int = 1) -> int:
        """
        时间转换成时间戳
        :param _time: 时间
        :param time_type: 1:不精确到毫秒 2：精确到毫秒
        :return: int 型的时间戳
        """
        if isinstance(_time, str):
            datetime_format = datetime.strptime(_time, "%Y-%m-%d %H:%M:%S")
            timestamp = int(mktime(datetime_format.timetuple()))
        elif isinstance(_time, datetime):
            timestamp = int(mktime(_time.timetuple()))
        elif isinstance(_time, datetime):
            timestamp = int(mktime(_time.timetuple()))
        else:
            raise ValueError('时间类型错误，只接受 str,datetime')
        # 判断需要的类型
        if time_type == 1:
            return timestamp
        elif time_type == 2:
            return timestamp * 1000
        else:
            raise ValueError('time_type in (1,2)')

    def last_monday(self):
        """
        上周一
        :return:
        """
        print(datetime.now().weekday())
        last_monday = self.calculate_time(days=-datetime.now().weekday() - 7, time_type='datetime', time_format='D')
        return last_monday


if __name__ == '__main__':
    # t = str(TimeUtils.calculate_time(time_format='D', time_type='datetime', days=-1))
    t = TimeUtils().last_monday()
