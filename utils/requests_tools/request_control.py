#!/usr/bin/env python
# -*- coding: utf-8 -*-
import ast
import os
import random
import time
from typing import Tuple, Dict, Union, Text, Any
from functools import wraps
from json import loads, dumps
from json.decoder import JSONDecodeError

import urllib
from demjson import encode
import requests
import urllib3
from requests_toolbelt import MultipartEncoder
from urllib import parse

from utils.logging.log_decorator import INFO
from common.setting import ensure_path_sep
from utils.other.models import RequestType
from utils.logging.log_decorator import log_decorator
from utils.database.mysql_control import AssertExecution
from utils.logging.run_time_decorator import execution_duration
from utils.allure.allure_tools import allure_step, allure_step_no, allure_attach
from utils.read_files_tools.regular_control import cache_regular
from utils.requests_tools.set_current_request_cache import SetCurrentRequestCache
from utils.other.models import TestCase, ResponseData
from utils import config

# 屏蔽InsecureRequestWarning报错
urllib3.disable_warnings(urllib3.exceptions.InsecureRequestWarning)


class RequestControl:
    """ 封装请求 """

    def __init__(self, yaml_case=None):
        if yaml_case:
            self.__yaml_case = TestCase(**yaml_case)

    def file_data_exit(self, file_data) -> None:
        """判断上传文件时，data参数是否存在"""
        # 兼容又要上传文件，又要上传其他类型参数
        try:
            _data = self.__yaml_case.data
            for key, value in ast.literal_eval(cache_regular(str(_data)))['data'].items():
                file_data[key] = value
        except KeyError:
            ...

    @classmethod
    def multipart_data(cls, file_data: Dict):
        """ 处理上传文件数据 """
        multipart = MultipartEncoder(
            fields=file_data,  # 字典格式
            boundary='-----------------------------' + str(random.randint(int(1e28), int(1e29 - 1)))
        )
        return multipart

    @classmethod
    def check_headers_str_null(cls, headers: Dict) -> Dict:
        """
        兼容用户未填写headers或者header值为int
        @return:
        """
        headers = ast.literal_eval(cache_regular(str(headers)))
        if headers is None:
            headers = {"headers": None}
        else:
            for key, value in headers.items():
                if not isinstance(value, str):
                    headers[key] = str(value)
        return headers

    @classmethod
    def multipart_in_headers(cls, request_data: Dict, header: Dict):
        """ 判断处理header为 Content-Type: multipart/form-data"""
        header = ast.literal_eval(cache_regular(str(header)))
        request_data = ast.literal_eval(cache_regular(str(request_data)))

        if header is None:
            header = {"headers": None}
        else:
            # 将header中的int转换成str
            for key, value in header.items():
                if not isinstance(value, str):
                    header[key] = str(value)
            if "multipart/form-data" in str(header.values()):
                # 判断请求参数不为空, 并且参数是字典类型
                if request_data and isinstance(request_data, dict):
                    # 当 Content-Type 为 "multipart/form-data"时，需要将数据类型转换成 str
                    for key, value in request_data.items():
                        if not isinstance(value, str):
                            request_data[key] = str(value)

                    request_data = MultipartEncoder(request_data)
                    header['Content-Type'] = request_data.content_type

        return request_data, header

    def file_prams_exit(self) -> Dict:
        """判断上传文件接口，文件参数是否存在"""
        try:
            params = self.__yaml_case.data['params']
        except KeyError:
            params = None
        return params

    @classmethod
    def text_encode(cls, text: Text) -> Text:
        """unicode 解码"""
        return text.encode("utf-8").decode("utf-8")

    @classmethod
    def response_elapsed_total_seconds(cls, res) -> float:
        """获取接口响应时长"""
        try:
            return round(res.elapsed.total_seconds() * 1000, 2)
        except AttributeError:
            return 0.00

    def upload_file(self) -> Tuple:
        """
        判断处理上传文件
        :return:
        """
        # 处理上传多个文件的情况
        _files = []
        file_data = {}
        # 兼容又要上传文件，又要上传其他类型参数
        self.file_data_exit(file_data)
        _data = self.__yaml_case.data
        for key, value in ast.literal_eval(cache_regular(str(_data)))['file'].items():
            file_path = ensure_path_sep("\\Files\\" + value)
            file_data[key] = (value, open(file_path, 'rb'), 'application/octet-stream')
            _files.append(file_data)
            # allure中展示该附件
            allure_attach(source=file_path, name=value, extension=value)
        multipart = self.multipart_data(file_data)
        # ast.literal_eval(cache_regular(str(_headers)))['Content-Type'] = multipart.content_type
        self.__yaml_case.headers['Content-Type'] = multipart.content_type
        params_data = self.file_prams_exit()
        return multipart, params_data, self.__yaml_case

    def request_type_for_json(self, headers: Dict, method: Text, **kwargs):
        """ 判断请求类型为json格式 """
        _headers = self.check_headers_str_null(headers)
        _data = self.__yaml_case.data
        _url = self.__yaml_case.url
        # verify 关闭SSL认证
        res = requests.request(
            method=method,
            url=cache_regular(str(_url)),
            json=ast.literal_eval(cache_regular(str(_data))),
            data={},
            headers=_headers,
            verify=False,
            params=None,
            **kwargs
        )
        return res

    def request_type_for_none(self, headers: Dict, method: Text, **kwargs) -> object:
        """判断 requestType 为 None"""
        _headers = self.check_headers_str_null(headers)
        _url = self.__yaml_case.url
        res = requests.request(
            method=method,
            url=cache_regular(_url),
            data=None,
            headers=_headers,
            verify=False,
            params=None,
            **kwargs
        )
        return res

    def request_type_for_params(self, headers: Dict, method: Text, **kwargs):
        """处理 requestType 为 params """
        _data = self.__yaml_case.data
        url = self.__yaml_case.url
        if _data is not None:
            # url 拼接的方式传参
            params_data = "?"
            for key, value in _data.items():
                if value is None or value == '':
                    params_data += (key + "&")
                else:
                    params_data += (key + "=" + str(value) + "&")
            url = self.__yaml_case.url + params_data[:-1]
        _headers = self.check_headers_str_null(headers)
        res = requests.request(
            method=method,
            url=cache_regular(url),
            headers=_headers,
            verify=False,
            data={},
            params=None,
            **kwargs)
        return res

    def request_type_for_file(self, method: Text, headers, **kwargs):
        """处理 requestType 为 file 类型"""
        multipart = self.upload_file()
        yaml_data = multipart[2]
        _headers = multipart[2].headers
        _headers = self.check_headers_str_null(_headers)
        res = requests.request(
            method=method,
            url=cache_regular(yaml_data.url),
            data=multipart[0],
            params=multipart[1],
            headers=ast.literal_eval(cache_regular(str(_headers))),
            verify=False,
            **kwargs
        )
        return res

    def request_type_for_data(self, headers: Dict, method: Text, **kwargs):
        """判断 requestType 为 data 类型"""
        data = self.__yaml_case.data
        _data, _headers = self.multipart_in_headers(
            ast.literal_eval(cache_regular(str(data))),
            headers
        )
        _url = self.__yaml_case.url
        res = requests.request(
            method=method,
            url=cache_regular(_url),
            data=_data,
            headers=_headers,
            verify=False,
            **kwargs)
        return res

    @classmethod
    def get_export_api_filename(cls, res):
        """ 处理导出文件 """
        content_disposition = res.headers.get('content-disposition')
        filename_code = content_disposition.split("=")[-1]  # 分隔字符串，提取文件名
        filename = urllib.parse.unquote(filename_code)  # url解码
        return filename

    def request_type_for_export(self, headers: Dict, method: Text, **kwargs):
        """判断 requestType 为 export 导出类型"""
        _headers = self.check_headers_str_null(headers)
        _data = self.__yaml_case.data
        _url = self.__yaml_case.url
        res = requests.request(
            method=method,
            url=cache_regular(_url),
            json=ast.literal_eval(cache_regular(str(_data))),
            headers=_headers,
            verify=False,
            stream=False,
            data={},
            **kwargs)
        filepath = os.path.join(ensure_path_sep("\\Files\\"), self.get_export_api_filename(res))  # 拼接路径
        if res.status_code == 200:
            if res.text:  # 判断文件内容是否为空
                with open(filepath, 'wb') as file:
                    # iter_content循环读取信息写入，chunk_size设置文件大小
                    for chunk in res.iter_content(chunk_size=1):
                        file.write(chunk)
            else:
                print("文件为空")

        return res

    @classmethod
    def _request_body_handler(cls, data: Dict, request_type: Text) -> Union[None, Dict]:
        """处理请求参数 """
        if request_type.upper() == 'PARAMS':
            return None
        else:
            return data

    @classmethod
    def _sql_data_handler(cls, sql_data, res):
        """处理 sql 参数 """
        # 判断数据库开关，开启状态，则返回对应的数据
        if config.mysql_db.switch and sql_data is not None:
            sql_data = AssertExecution().assert_execution(
                _sql=sql_data,
                resp=res.json()
            )

        else:
            sql_data = {"sql": None}
        return sql_data

    def _check_params(self, res, yaml_data: "TestCase", ) -> "ResponseData":
        data = ast.literal_eval(cache_regular(str(yaml_data.data)))
        _data = {
            "url": res.url,
            "is_run": yaml_data.is_run,
            "detail": yaml_data.detail,
            "response_data": res.text,
            # 这个用于日志专用，判断如果是get请求，直接打印url
            "request_body": self._request_body_handler(
                data, yaml_data.requestType
            ),
            "method": res.request.method,
            "sql_data": self._sql_data_handler(sql_data=ast.literal_eval(cache_regular(str(yaml_data.sql))), res=res),
            "yaml_data": yaml_data,
            "headers": res.request.headers,
            "cookie": res.cookies,
            "assert_data": yaml_data.assert_data,
            "res_time": self.response_elapsed_total_seconds(res),
            "status_code": res.status_code,
            "teardown": yaml_data.teardown,
            "teardown_sql": yaml_data.teardown_sql,
            "body": data
        }
        # 抽离出通用模块，判断 http_request 方法中的一些数据校验
        return ResponseData(**_data)

    @classmethod
    def api_allure_step(
            cls,
            *,
            url: Text,
            headers: Any,
            method: Text,
            data: Any,
            assert_data: Any,
            res_time: Text,
            res: Any,
            http_code: Any
    ) -> None:
        # 在allure中记录请求数据
        allure_step_no(f"请求URL: {url}")
        allure_step_no(f"请求方式: {method}")
        allure_step("请求头: ", headers)
        allure_step("请求数据: ", data)
        allure_step("预期数据: ", assert_data)
        _res_time = res_time
        allure_step_no(f"响应耗时(ms): {str(_res_time)}")
        if http_code in [200]:
            allure_step("响应结果: ", res)
        else:
            allure_step("响应结果: ", "{'http_code':%s}" % http_code)

    @log_decorator(True)
    @execution_duration(3000)
    # @encryption("md5")
    def http_request(self, dependent_switch=True, **kwargs):
        """
        请求封装
        :param dependent_switch:
        :param kwargs:
        :return:
        """
        from utils.requests_tools.dependent_case import DependentCase
        requests_type_mapping = {
            RequestType.JSON.value: self.request_type_for_json,
            RequestType.NONE.value: self.request_type_for_none,
            RequestType.PARAMS.value: self.request_type_for_params,
            RequestType.FILE.value: self.request_type_for_file,
            RequestType.DATA.value: self.request_type_for_data,
            RequestType.EXPORT.value: self.request_type_for_export
        }

        is_run = ast.literal_eval(cache_regular(str(self.__yaml_case.is_run)))
        # 判断用例是否执行
        if is_run is True or is_run is None:
            # 处理多业务逻辑
            if dependent_switch is True:
                DependentCase(self.__yaml_case).get_dependent_data()

            res = requests_type_mapping.get(self.__yaml_case.requestType)(
                headers=self.__yaml_case.headers,
                method=self.__yaml_case.method,
                **kwargs
            )

            if self.__yaml_case.sleep is not None:
                time.sleep(self.__yaml_case.sleep)

            _res_data = self._check_params(
                res=res,
                yaml_data=self.__yaml_case)

            self.api_allure_step(
                url=_res_data.url,
                headers=str(_res_data.headers),
                method=_res_data.method,
                data=str(_res_data.body),
                assert_data=str(_res_data.assert_data),
                res_time=str(_res_data.res_time),
                res=_res_data.response_data,
                http_code=_res_data.status_code
            )
            # 将当前请求数据存入缓存中
            SetCurrentRequestCache(
                current_request_set_cache=self.__yaml_case.current_request_set_cache,
                request_data=self.__yaml_case.data,
                response_data=res
            ).set_caches_main()

            return _res_data


from utils.cache_process.cache_control import CacheHandler


class FunctionTools:

    @staticmethod
    def request_processes(func):
        @wraps(func)
        def wraps_method(*args, **kwargs):
            request_method = func.__name__
            url = ''
            client = ''
            params = dict()

            # 获得原始请求的入参
            is_assert_result = True
            if args:
                url = args[0]
                params = args[1]
                data = args[2]
                try:
                    client = str(args[2]).lower()
                    is_assert_result = args[3]
                except IndexError:
                    pass

            elif kwargs:
                url = kwargs.get('url', None)
                params = kwargs.get('params', None)
                data = kwargs.get('data', None)
                client = str(kwargs.get('client', None)).lower()
                is_assert_result = kwargs.get('is_assert_result', None)

            if url[0:7] == 'http://' or url[0:8] == 'https://':
                # 直接使用传入的全链接
                base_url = ''
            else:
                # 获取 Api 的 URL
                base_url = config.host

            # 组装 Headers
            headers = dict()
            # headers['Content-Type'] = 'application/json'

            # 入参参数统一兼容
            if isinstance(params, str):
                try:
                    # 如果能转成功代表是JSON类型使用
                    loads(params)
                except TypeError:
                    raise ValueError("您传入的[params]有误")
            elif isinstance(params, dict):
                params = dumps(params)
            elif params is None or params == '':
                pass
            else:
                raise ValueError("您传入的[params]有误")

            if client == "app":
                headers['x-api-key'] = FunctionTools.get_login_token(client)
            elif client in ['admin']:
                headers['token'] = FunctionTools.get_login_token(client)

            INFO.logger.info("Request Method： %s" % str(request_method).upper())
            INFO.logger.info("Request URL：" + base_url + url)
            # 控制台输出太多暂时注释
            INFO.logger.info("Request Headers:" + encode(headers).encode("GBK").decode("unicode_escape"))
            if params:
                INFO.logger.info("Request Data：" + encode(loads(params)).encode("GBK").decode("unicode_escape"))
            if data:
                INFO.logger.info("Request Data：" + str(data))
            # 调用接口
            try:

                if request_method == 'post':
                    if data:
                        params = parse.urlencode(data)
                        result = requests.post(url=base_url + url+ '?' + params, headers=headers, timeout=40)
                    else:
                        result = requests.post(url=base_url + url, data=params, headers=headers, timeout=40)
                elif request_method == 'get':
                    if data:
                        params = parse.urlencode(data)
                        result = requests.get(url=base_url + url + '?' + params, headers=headers, timeout=40)
                    else:
                        result = requests.get(url=base_url + url, data=params, headers=headers, timeout=40)
                else:
                    raise ValueError('request_method 请求方法错误')
            except ConnectionError or TimeoutError:
                raise AssertionError('接口请求超时')
            result_json = FunctionTools.result_processor(url, result)

            return result_json

        return wraps_method

    @classmethod
    def result_processor(cls, url, result):
        """
        :param url: 接口名称
        :param result: 返回值
        :return:
        """
        request_time = result.elapsed.total_seconds()
        try:
            assert request_time <= 30
        except AssertionError:
            INFO.logger.info("Request Time：" + str(request_time))
            raise AssertionError("请求响应时间过长！")

        try:
            assert result.status_code == 200
        except AssertionError:
            INFO.logger.info("Http Code：" + str(result.status_code))
            INFO.logger.info("Result Data：" + str(result.text[:2000]))
            raise AssertionError("请求出错！")

        try:
            result_json = result.json()
            INFO.logger.info("Result Data：" + encode(result_json).encode("GBK").decode("unicode_escape"))
            return result_json

        except JSONDecodeError:
            INFO.logger.info("Result Data：" + str(result.text[:2000]))

    @classmethod
    def get_login_token(cls, client):
        """
        :param client:
        :return: JWT token
        """
        if client == 'app':
            token = CacheHandler.get_cache('x-api-key')
            return token
        elif client == 'admin':
            token = CacheHandler.get_cache('admin_token')
            return token
        else:
            raise ("传入的client：" + client + "错误")


class HttpRequest:
    """
    使用范例:
    from common.request import HttpRequest
    data = dict()
    data['key'] = 'value'
    HttpRequest.post(url=self.base_url, params=data, client='app')
    """

    @staticmethod
    @FunctionTools.request_processes
    def post(url="", params=None, data=None, client="", **kwargs):
        """
        可使用：app/admin
        :param url: 如果传入的是以HTTP开始的全链接请求，不再拼接BaseUrl
        :param params: 如果使用Json.dumps自动以application/json方式请求；如果类型为dict以from-data请求
        :param client: app,admin
        :return:
        """
        pass

    @staticmethod
    @FunctionTools.request_processes
    def get(url="", params=None, data=None, client="", is_assert_result=True, **kwargs):
        pass


if __name__ == '__main__':
    params = dict()
    params['protocol'] = 1
    params['isToken'] = 1
    from urllib import parse

    # 请求归集
    HttpRequest.post(url=f'/manager/wallet-order/collect', data=params, client='admin')
