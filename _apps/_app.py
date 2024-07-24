#!/usr/bin/env python
# -*- coding: utf-8 -*-

# @Author  : linlvfei2008@126.com
# @Time    : 2022/1/1 18:07
# @Site    : https://gitee.com/chunhuayuyun
from datetime import date

from flask import Flask as _Flask
from flask.json.provider import DefaultJSONProvider
# from flask.json import JSONEncoder as _JSONEncoder
from flask_cors import CORS
from werkzeug.exceptions import HTTPException
from flasgger import Swagger
from sqlalchemy.orm import declarative_base
from sqlalchemy import create_engine

from setting import SQLALCHEMY_DATABASE_URL, SQLALCHEMY_POOL_SIZE
from app.libs.error import APIException
from app.libs.error_code import ServerError
from app.views import create_blueprint
from app.libs.base_model import db


class JSONEncoder(DefaultJSONProvider):
    # class JSONEncoder(_JSONEncoder):
    def default(self, o):
        if hasattr(o, 'keys') and hasattr(o, '__getitem__'):
            return dict(o)
        if isinstance(o, date):
            return o.strftime('%Y-%m-%d %H:%M:%S')
        if isinstance(o, str):
            return str(o)
        if isinstance(o, int):
            return int(o)

        raise ServerError()


class Flask(_Flask):
    json_encoder = JSONEncoder


app = Flask(__name__)
Swagger(app)
# 配置
app.config['SQLALCHEMY_DATABASE_URI'] = SQLALCHEMY_DATABASE_URL
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = True
app.config['SQLALCHEMY_POOL_SIZE'] = SQLALCHEMY_POOL_SIZE

# 允许跨域
CORS(app, resources=r'/*')

# 注册路由 url_prefix='/v1'
app.register_blueprint(create_blueprint())


Base = declarative_base()
engine = create_engine(SQLALCHEMY_DATABASE_URL)
Base.metadata.create_all(engine)

db.init_app(app)
with app.app_context():
    db.create_all()


@app.errorhandler(Exception)
def framework_error(e):
    """
    捕捉所有异常，处理成通用的异常类型
    :param e: 通用异常
    :return:
    """
    if isinstance(e, APIException):
        return e
    if isinstance(e, HTTPException):
        code = e.code
        msg = e.description
        data = None
        return APIException(msg, code, data)
    else:
        # 调试模式
        if not app.config['DEBUG']:
            return ServerError()
        else:
            raise e


if __name__ == '__main__':
    app.run(host='127.0.0.1', port=80, debug=True)
