#!/usr/bin/env python
# -*- coding: utf-8 -*-
# @Author: linlvfei2008@126.com
# @Date: 2023/9/2  22:11
# @Describe: 各类测试用例内容替换方法，见继承的父类
import random

from faker import Faker

from utils.context_function.sql_assert import SQLAssert
from utils.context_function.time import TimeUtils
from utils.context_function.system import SystemUtils
from utils.context_function.redis_func import RedisUtils


class Context(SQLAssert, TimeUtils, SystemUtils, RedisUtils):

    def __init__(self):
        """
        如果重写了__init__ 时，要继承父类的构造方法，可以使用 super 关键字：
        super(child，self).__init__(参数1，参数2，....)
        prent.__init__(self,参数1，参数2，...)
        """
        super().__init__()
        RedisUtils.__init__(self)

        # Faker库介绍 https://blog.csdn.net/SuGeLaZuo/article/details/113995863
        self.faker = Faker(locale='zh_CN')

    @classmethod
    def random_int(cls, a, b) -> int:
        """
        :return: a-b的随机数整数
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

    def get_password(self,len=6) -> str:
        """
        :return:生成长度为6的密码
        """
        return self.faker.password(length=int(len), special_chars=False, digits=True, upper_case=False, lower_case=False)

    def get_bank_card(self) -> str:
        """
        随机生成银行卡号
        :return:
        """
        return self.faker.bban()
