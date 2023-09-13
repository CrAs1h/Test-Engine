# _*_ coding: utf-8 _*_
# Time:     2023/9/13 20:14
# Author:   Otter.Lin
# Describe:
from requests import post
from utils.logging.log_decorator import INFO


class XXLJobRequest:
    """
    用于触发定时任务（执行一次）
    """

    def __init__(self):
        self._base_url = "http://192.168.10.212:51024"

        self._trigger_url = "/jobinfo/trigger"
        self._list_url = "/jobinfo/pageList"
        self._headers = dict()
        self._headers['Cookie'] = ("XXL_JOB_LOGIN_IDENTITY=7b226964223a312c22757365726e616d65223a2261646d696e222"
                                   "c2270617373776f7264223a226531306164633339343962613539616262653536653035376632"
                                   "306638383365222c22726f6c65223a312c227065726d697373696f6e223a22227d")

    def get_job_list(self, job_group: int = 2):
        """
        获取所有理财相关的定时任务
        :param job_group: 默认为2 理财分组
        :return:
        """
        data = dict()
        data['jobGroup'] = job_group
        data['triggerStatus'] = -1
        data['start'] = 0
        data['length'] = 50
        result = post(url=self._base_url + self._list_url, data=data, headers=self._headers).json()
        try:
            return result['data']
        except KeyError:
            INFO.logger.error(f"任务执行失败")
            return list()

    def trigger(self, job_func: str = None, job_group: int = 2) -> bool:
        """
        触发定时任务
        :param job_func: 执行的方法名
        :param job_group: JOB分组
        :return:
        """
        try:
            job_id = 0
            for job_info in self.get_job_list(job_group=job_group):
                if job_func == job_info['executorHandler']:
                    job_id = job_info['id']

            if job_id == 0:
                INFO.logger.error(f"<{job_func}>任务执行失败")
                return False

            data = dict()
            data['id'] = job_id
            result = post(url=self._base_url + self._trigger_url, data=data, headers=self._headers).json()
            if result['code'] == 200:
                INFO.logger.info(f"<{job_func}>任务执行成功")
                return True
        except KeyError:
            INFO.logger.error(f"<{job_func}>任务执行失败")
            return False


if __name__ == '__main__':
    x = XXLJobRequest()
    x.trigger('FinanceFlexibleProfitJobHandler')
