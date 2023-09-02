#!/usr/bin/env python
# -*- coding: utf-8 -*-
# @Author: linlvfei2008@126.com
# @Date: 2023/9/2  22:11
# @Describe:
import random

from faker import Faker

from utils.context_function.sql_assert import SQLAssert
from utils.context_function.time import TimeUtils
from utils.context_function.system import SystemUtils
from utils.context_function.redis import RedisUtils


class Context(SQLAssert, TimeUtils, SystemUtils, RedisUtils):
    """ 正则替换 """

    def __init__(self):
        """
        https://blog.csdn.net/SuGeLaZuo/article/details/113995863
        """
        super().__init__()
        self.faker = Faker(locale='zh_CN')

    @classmethod
    def random_int(cls, a, b) -> int:
        """
        :return: 随机数
        """
        _data = random.randint(int(a), int(b))
        return _data

    def get_phone(self) -> int:
        """
        :return: 随机生成手机号码
        """
        phone = self.faker.phone_number()
        return phone

    def get_id_number(self) -> int:
        """
        :return: 随机生成身份证号码
        """
        id_number = self.faker.ssn()
        return id_number

    def get_female_name(self) -> str:
        """
        :return: 女生姓名
        """
        female_name = self.faker.name_female()
        return female_name

    def get_male_name(self) -> str:
        """
        :return: 男生姓名
        """
        male_name = self.faker.name_male()
        return male_name

    def get_email(self) -> str:
        """
        :return: 生成邮箱
        """
        email = self.faker.email()
        return email

    def get_address(self) -> str:
        """

        :return:生成随机地址
        """
        address = self.faker.address()[:-7]
        return address

    def get_company(self) -> str:
        """

        :return:生成随机公司
        """
        return self.faker.company()

    def get_random_context(self) -> str:
        """
        :return:生成随机内容文本
        """
        return str(self.faker.texts(ext_word_list=None)[0]).replace("\n", '')

    def get_password(self) -> str:
        """
        :return:生成长度为6的密码
        """
        return self.faker.password(length=6, special_chars=False, digits=True, upper_case=False, lower_case=False)

    def get_bank_card(self) -> str:
        return self.faker.bban()
