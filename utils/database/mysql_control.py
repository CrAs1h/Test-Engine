#!/usr/bin/env python
# -*- coding: utf-8 -*-
import ast
from functools import wraps
import datetime
import decimal
from warnings import filterwarnings
from typing import List, Union, Text, Dict

import pymysql
from pymysql.err import ProgrammingError, OperationalError

from utils import config
from utils.logging.log_control import ERROR
from utils.read_files_tools.regular_control import sql_regular
from utils.read_files_tools.regular_control import cache_regular
from utils.other.exceptions import DataAcquisitionFailed, ValueTypeError
from utils.logging.log_decorator import INFO

# 忽略 Mysql 告警信息
filterwarnings("ignore", category=pymysql.Warning)


class MysqlDB:
    if config.mysql_db.switch:

        def __init__(self, special=False):

            try:
                host = config.mysql_db.host
                if special and host == '192.168.10.79':
                    # 如果是测试环境的地址,且是特殊的数据库,采用分连接的方式进行连接
                    host, user, password, port = '192.168.10.245', 'superex', 'TS_superex245', 3306
                else:
                    # 根据连接地址获取账号密码
                    user, password, port = self.get_connect_info(host)
                # 建立数据库连接
                self.conn = pymysql.connect(
                    host=host,
                    user=user,
                    password=password,
                    port=port
                )
                # 使用 cursor 方法获取操作游标，得到一个可以执行sql语句，并且操作结果为字典返回的游标
                self.cur = self.conn.cursor(cursor=pymysql.cursors.DictCursor)
            except AttributeError as error:
                ERROR.logger.error("数据库连接失败，失败原因 %s", error)

        def __del__(self):
            try:
                # 关闭游标
                self.cur.close()
                # 关闭连接
                self.conn.close()
            except AttributeError as error:
                ERROR.logger.error("数据库连接失败，失败原因 %s", error)

        @staticmethod
        def get_connect_info(host):
            """
            # 根据连接地址获取账号密码
            :param host:
            :return:
            """
            if host == '192.168.66.110':
                return 'test-superex', 'TEST_Jd4W3zIYZmUboJZ', 3306
            elif host == '192.168.66.111':
                return 'dev_nova', 'DEV_LGPOiBLFdlPsh5W', 3306
            else:
                raise ValueTypeError('请前往mysql_control 配置账号密码')

        def query(self, _sql: Text, state="all", is_print: bool = True):
            """
            查询
            :param _sql:
            :param state:  all 是默认查询全部
            :param is_print: 是否打印查询结果
            :return:
            """
            try:
                if is_print:
                    INFO.logger.info('执行SQL:  ' + _sql)
                self.cur.execute(_sql)

                if state == "all":
                    # 查询全部
                    data = self.cur.fetchall()
                elif state == 'only':
                    # 查询唯一数据
                    data = self.cur.fetchall()
                    if len(data) > 1:
                        raise AssertionError(f'唯一的数据查询结果不唯一，SQL{_sql}')
                    elif len(data) == 1:
                        data = data[0]
                    else:
                        data = []
                else:
                    # 查询单条
                    data = self.cur.fetchone()
                return data
            except AttributeError as error_data:
                ERROR.logger.error("数据库连接失败，失败原因 %s", error_data)
                raise

        def execute(self, _sql: Text):
            """
            更新 、 删除、 新增
            :param _sql:
            :return:
            """
            try:
                INFO.logger.warning(_sql)
                # 使用 execute 操作 sql
                rows = self.cur.execute(_sql)
                INFO.logger.warning(f"执行数据数：{rows}")
                if rows > 10:
                    confirm = input('当前删除的记录大于10条，请输入【1】确认')
                    if confirm == '1':
                        self.conn.commit()
                else:
                    # 提交事务
                    self.conn.commit()
                    return rows
            except AttributeError as error:
                ERROR.logger.error("数据库连接失败，失败原因 %s", error)
                # 如果事务异常，则回滚数据
                self.conn.rollback()
                raise

        @classmethod
        def sql_data_handler(cls, query_data, data):
            """
            处理部分类型sql查询出来的数据格式
            @param query_data: 查询出来的sql数据
            @param data: 数据池
            @return:
            """
            # 将sql 返回的所有内容全部放入对象中
            for key, value in query_data.items():
                if isinstance(value, decimal.Decimal):
                    data[key] = float(value)
                elif isinstance(value, datetime.datetime):
                    data[key] = str(value)
                else:
                    data[key] = value
            return data

        def async_for_update(self, sql_text):
            """
            异步事务测试专用
            :param sql_text: 查询语句，只能执行查询
            """
            # 创建指针
            self.cur.execute(sql_text)
            result = self.cur.fetchall()

            return result


class SetUpMySQL(MysqlDB):
    """ 处理前置sql """

    def setup_sql_data(self, _sql: Union[List, None]) -> Dict:
        """
        处理前置请求sql
        :param _sql:
        :return:
        """
        _sql = ast.literal_eval(cache_regular(str(_sql)))
        try:
            data = {}
            if _sql is not None:
                for i in _sql:
                    # 判断断言类型为查询类型的时候，
                    if i[0:6].upper() == 'SELECT':
                        sql_date = self.query(_sql=i)[0]
                        for key, value in sql_date.items():
                            data[key] = value
                    else:
                        self.execute(_sql=i)
            return data
        except IndexError as exc:
            raise DataAcquisitionFailed("sql 数据查询失败，请检查setup_sql语句是否正确") from exc


class AssertExecution(MysqlDB):
    """ 处理断言sql数据 """

    def assert_execution(self, _sql: list, resp) -> dict:
        """
        执行 sql, 负责处理 yaml 文件中的断言需要执行多条 sql 的场景，最终会将所有数据以对象形式返回
        :param resp: 接口响应数据
        :param _sql: sql
        :return:
        """
        try:
            if isinstance(_sql, list):

                data = {}
                _sql_type = ['UPDATE', 'update', 'DELETE', 'delete', 'INSERT', 'insert']
                if any(i in _sql for i in _sql_type) is False:
                    for i in _sql:
                        # 判断sql中是否有正则，如果有则通过jsonpath提取相关的数据
                        _sql = sql_regular(i, resp)
                        if _sql is not None:
                            # for 循环逐条处理断言 sql
                            query_data = self.query(_sql)[0]
                            data = self.sql_data_handler(query_data, data)
                        else:
                            raise DataAcquisitionFailed(f"该条sql未查询出任何数据, {_sql}")
                else:
                    raise DataAcquisitionFailed("断言的 sql 必须是查询的 sql")
            else:
                raise ValueTypeError("sql数据类型不正确，接受的是list")
            return data
        except Exception as error_data:
            ERROR.logger.error("数据库连接失败，失败原因 %s", error_data)
            raise error_data


class SqlTools:
    @staticmethod
    def table_custom_condition(func):
        """
        多个条件用 And 查找，不支持其他逻辑表达式
        自定义条件的查询方法，适用于单表 + 组合条件
        兼容 is null   is not null  <   >   <>  in like between这几种条件方式，
        使用方法 key = '< 555' ;  key = 'is null'    key = "in (1,2,3)"     'like *value*'
        可使用 order_by limit
        不适用与多表或者聚合联查、高级函数、多次判断相同的字段
        :return: 查询集合 list
        """

        @wraps(func)
        def sql_transfer(*args, **kwargs):

            # 条件
            condition = ""
            # 排序方式
            order_by = ''
            # 条数
            limit = 0
            # 是否需要直接执行断言
            assert_flag = False
            # 是否需要输出日志
            is_print = True
            for key, value in kwargs.items():
                if key == 'order_by':
                    order_by = f' order by {value}'
                elif str(value).lower().strip(' ') in ['is null', 'is not null']:
                    condition += f' and {key} {value}'
                elif str(value).strip(' ')[:1] in ['<', '>'] or str(value).strip(' ')[:1] == '<>':
                    condition += f' and {key}{value}'
                elif str(value).lower()[:2] == "in":
                    condition += f' and {key} {value}'
                elif str(value).lower()[:4] == "like":
                    condition += f' and {key} {value}'
                elif str(value).lower()[:7] == "between":
                    condition += f' and {key} {value}'
                elif key == 'limit':
                    limit = value
                elif key == '_assert':
                    assert_flag = True
                elif key == '_is_print':
                    is_print = value
                else:
                    condition += f" and {key}='{value}'"
            _sql = func(*args, **kwargs)
            if condition == '':
                _sql = _sql + condition[4:] + order_by
            else:
                _sql = _sql + ' where' + condition[4:] + order_by

            if limit != 0:
                _sql = _sql + ' limit ' + str(limit)

            # 因为开发环境采用多库连接,而测试环境没有,这边通过标记数据库名称来选择开发环境的连接
            database_name = _sql[_sql.find('`') + 1:_sql.find('`.')]
            if database_name in ['superex_otc', 'superex_activity']:
                # 开发环境采用多数据库的方法
                my_db = MysqlDB(special=True)
            else:
                my_db = MysqlDB()

            try:
                result = my_db.query(_sql, is_print=is_print)
            except (ProgrammingError, OperationalError):
                raise ValueError(_sql)
            if assert_flag:
                assert len(result) == 1

            return result

        return sql_transfer

    @staticmethod
    def custom_sql(func):
        """
        自定义任意SQL语句
        :return 查询集合 list
        """

        @wraps(func)
        def sql_transfer(*args, **kwargs):
            my_db = MysqlDB()
            INFO.logger.info(args)
            _sql = func(*args, **kwargs)
            result = my_db.query(_sql)

            return result

        return sql_transfer

    @staticmethod
    def update_sql(func):
        """
        更新SQL语句
        :return 查询集合 list
        """

        @wraps(func)
        def sql_transfer(*args, **kwargs):
            my_db = MysqlDB()
            INFO.logger.info(args)
            _sql = func(*args, **kwargs)[0]
            result = my_db.execute(_sql)

            return result

        return sql_transfer


if __name__ == '__main__':
    # a = MysqlDB()
    # t = a.query('select * from `superex_finance`.deposit ')
    # print(t)
    # t = a.execute_select('select * from `superex_finance`.deposit ')
    # from model.superex_trade import SuperexTrade
    # from model.superex_otc import SuperexOtc
    #
    # SuperexTrade().currency()
    # SuperexOtc().otc_user_assets(user_id=1)
    db = MysqlDB()
    from pymysql.err import IntegrityError

    try:
        _sql = (f"INSERT INTO `superex_trade`.`spot_user_assets` (`tenant_id`, `user_id`, `currency`, `available`,"
                f" `frozen`,`create_time`) "
                f"VALUES (1, 20200001, 'et', 20000, 0,'2024-01-01 00:00:00')")
        db.execute(_sql)
    except IntegrityError:
        print(1)
