#!/usr/bin/env python
# -*- coding: utf-8 -*-

# @Author   : linlvfei2008@126.com
# @Time     :2021/1/1  19:42
# @File     ：base_model.PY
# @Site     : https://gitee.com/chunhuayuyun
from contextlib import contextmanager

from flask_sqlalchemy import SQLAlchemy as _SQLAlchemy
from flask_sqlalchemy.query import Query as BaseQuery
from sqlalchemy import Column, func, DATETIME, orm, inspect

from _apps.app.libs.error_code import Fail


class SQLAlchemy(_SQLAlchemy):
    @contextmanager
    def auto_commit(self):
        try:
            yield
            self.session.commit()
        except Exception as e:
            db.session.rollback()
            raise e


class Query(BaseQuery):
    def filter_by(self, **kwargs):
        # 如果没有特殊的说明，默认不查询删除的数据
        if 'delete_at' not in kwargs.keys():
            kwargs['delete_at'] = None
        return super(Query, self).filter_by(**kwargs)

    def get_or_404(self, _id, description=None):
        rv = self.get(_id)
        if not rv:
            raise Fail(
                msg='数据已被删除/找不到该数据'
            )
        return rv

    def first_or_404(self, description=None):
        rv = self.first()
        if not rv:
            raise Fail(
                msg='数据已被删除/找不到该数据'
            )
        return rv


# db = SQLAlchemy(query_class=Query, use_native_unicode='utf8')
db = SQLAlchemy(query_class=Query)


class Base(db.Model):
    __abstract__ = True
    create_at = Column(DATETIME, server_default=func.now(), comment='创建时间')
    update_at = Column(DATETIME, nullable=False, server_default=func.now(), onupdate=func.now(), comment='更新时间')
    delete_at = Column(DATETIME, nullable=True, comment='删除时间')

    # 本身不会实例化，需要加上装饰器才会实例化
    @orm.reconstructor
    def __init__(self):
        self.fields = []

    def keys(self):
        return self.fields

    def hide(self, *keys):
        """
        隐藏返回字段
        :param keys:
        :return:
        """
        for key in keys:
            self.fields.remove(key)
        return self

    def append(self, *keys):
        """
        新增返回字段
        :param keys:
        :return:
        """
        for key in keys:
            self.fields.append(key)
        return self

    def delete(self):
        """
        通用逻辑删除方法
        :return:
        """
        self.delete_at = func.now()


class MixinJSONSerializer:
    # Model可以不用定义Keys，返回所有数据
    def __init__(self):
        self.exclude = []
        self.fields = []

    @orm.reconstructor
    def init_on_load(self):
        self.exclude = []
        self.fields = []
        self.__prune_fields()

    def __prune_fields(self):
        columns = inspect(self.__class__).columns
        if not self.fields:
            all_columns = set(columns.keys())
            self.fields = list(all_columns - set(self.exclude))

    def hide(self, *args):
        for key in args:
            self.fields.remove(key)
        return self

    def keys(self):
        return self.fields

    def __getitem__(self, key):
        return getattr(self, key)
if __name__ == '__main__':
    from sqlalchemy.orm import declarative_base
    from _apps.setting import SQLALCHEMY_DATABASE_URL

    from sqlalchemy.orm import sessionmaker
    from sqlalchemy import create_engine
    Base = declarative_base()
    # 创建数据库引擎，这里以 SQL 为例
    engine = create_engine(SQLALCHEMY_DATABASE_URL)
    # 创建所有定义的表
    Base.metadata.create_all(engine)

    Session = sessionmaker(bind=engine)
