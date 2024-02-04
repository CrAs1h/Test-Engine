from _apps.app.libs.error import APIException


class Success(APIException):
    # 成功请求
    code = 200
    msg = 'success'
    data = None


class Fail(APIException):
    # 异常请求
    code = 201
    msg = 'fail'
    data = None


class ServerError(APIException):
    # 服务错误
    code = 500
    msg = 'sorry, we made a mistake.'
    data = None


class ParameterException(APIException):
    # 参数校验错误
    code = 400
    msg = 'invalid parameter'
    data = None


class NotFound(APIException):
    # 接口不存在
    code = 404
    msg = 'the api not found.'
    data = None


class AuthFailed(APIException):
    # Token失效
    code = 401
    data = None
    msg = 'authorization failed'


class Forbidden(APIException):
    code = 403
    data = None
    msg = 'forbidden, not in scope'
