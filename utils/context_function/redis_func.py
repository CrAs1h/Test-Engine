# _*_ coding: utf-8 _*_
# Time:     2023/8/31 16:06
# Author:   Otter.Lin
# Describe:


class RedisUtils:

    def __init__(self):
        from utils.database.redis_control import RedisHandler
        self._redis = RedisHandler()

    def get_email_verify_code(self, email: str) -> str:
        return self._redis.get_key('wallet:config:api_key:EOS')


if __name__ == '__main__':
    RedisUtils().get_email_verify_code('1')
