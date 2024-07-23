#!/usr/bin/env python
# -*- coding: utf-8 -*-
from typing import Text, Any

import redis

from utils import config


class RedisHandler:
    """
    redis 缓存读取封装
    """

    def __init__(self):
        self.charset = 'UTF-8'
        host = config.redis_db.host
        port, db, password = self._get_connect(host)
        self._redis = redis.Redis(
            host=host,
            port=port,
            password=password,
            # decode_responses=True,
            db=db
        )

    @staticmethod
    def _get_connect(host):
        if host == '192.168.66.112':
            return 6379, 0, 'TS_test_redis112'
        elif host == '192.168.66.113':
            return 6379, 0, 'TS_dev_redis113'
        else:
            raise ValueError('host 配置未填写')

    def set_string(self, name: Text, value, exp_time=None, exp_milliseconds=None, name_not_exist=False,
                   name_exit=False):
        """
        缓存中写入 str（单个）
        :param name: 缓存名称
        :param value: 缓存值
        :param exp_time: 过期时间（秒）
        :param exp_milliseconds: 过期时间（毫秒）
        :param name_not_exist: 如果设置为True，则只有name不存在时，当前set操作才执行（新增）
        :param name_exit: 如果设置为True，则只有name存在时，当前set操作才执行(修改）
        :return:
        """
        self._redis.set(
            name,
            value,
            ex=exp_time,
            px=exp_milliseconds,
            nx=name_not_exist,
            xx=name_exit
        )

    def key_exist(self, key: Text):
        """
        判断redis中的key是否存在
        :param key:
        :return:
        """
        return self._redis.exists(key)

    def incr(self, key: Text):
        """
        使用 incr 方法，处理并发问题
        当 key 不存在时，则会先初始为 0, 每次调用，则会 +1
        :return:
        """
        self._redis.incr(key)

    def get_key(self, name: Any):
        """
        读取缓存
        :param name:
        :return:
        """
        value = self._redis.get(name).decode('utf-8').replace('"', '')
        return value

    def get_hget(self, name: Any, key: str):
        """
        https://www.dbs724.com/317134.html
        map 读取
        :param name:
        :param key:
        :return:
        """
        try:
            value = self._redis.hget(name, key).decode('utf-8')
        except AttributeError:
            value = str({"price": '0.0'})
        return value

    def set_many(self, *args, **kwargs):
        """
        批量设置
        支持如下方式批量设置缓存
        eg: set_many({'k1': 'v1', 'k2': 'v2'})
            set_many(k1="v1", k2="v2")
        :return:
        """
        self._redis.mset(*args, **kwargs)

    def get_many(self, *args):
        """获取多个值"""
        results = self._redis.mget(*args)
        return results

    def del_key(self, name):
        """
        删除缓存
        :param name:
        :return:
        """
        self._redis.delete(name)


class RedisUtils:
    def __init__(self):
        self.redis_handler = RedisHandler()

    def get_usdt_price(self, symbol: str, redis_key='spot:new:price'):
        redis_data = self.redis_handler.get_hget(redis_key, symbol)
        return eval(redis_data)['price']

    def get_free_spot_usdt_price(self, currency_id: str, redis_key='freeSpot:price'):
        redis_data = self.redis_handler.get_hget(redis_key, currency_id)
        return eval(redis_data)['price']


if __name__ == '__main__':
    # r = RedisHandler()
    u = RedisUtils()
    # u.get_usdt_price('btc')
    print(u.get_free_spot_usdt_price('64'))
