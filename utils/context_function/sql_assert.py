#!/usr/bin/env python
# -*- coding: utf-8 -*-
# @Author: linlvfei2008@126.com
# @Date: 2023/9/2  22:21
# @Describe:



class SQLAssert:

    def __init__(self):
        from utils.database.mysql_control import MysqlDB
        self.db = MysqlDB()

    def test_sql(self, id):
        a = self.db.query(
            'select * from superex_finance.deposit where id = %s' % id
        )[0]['id']
        return a


if __name__ == '__main__':
    SQLAssert().test_sql(521)
