# _*_ coding: utf-8 _*_
# Time:     2023/8/31 16:06
# Author:   Otter.Lin
# Describe:


class RedisUtils:

    def __init__(self):
        from utils.database.redis_control import RedisHandler
        self.redis = RedisHandler()

    def get_email_verify_code(self, email: str) -> str:
        print('*' * 100)
        return self.redis.get_key("user:validateCode:" + email)
