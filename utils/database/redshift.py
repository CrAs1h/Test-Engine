import psycopg2

from utils import config
from utils.logging.log_decorator import INFO, ERROR


class RedShift:
    def __init__(self):
        self._conn = psycopg2.connect(
            host=config.redshift.host,
            database=config.redshift.database,
            port=config.redshift.port,
            user=config.redshift.user,
            password=config.redshift.password
        )
        self._cur = self._conn.cursor()

    def __del__(self):
        # 关闭游标
        self._cur.close()
        # 关闭连接
        self._conn.close()

    def query(self, sql: str, state="all", is_print: bool = False):
        """
        查询
        :param sql:
        :param state:  all 是默认查询全部
        :param is_print: 是否打印查询结果
        :return:
        """
        try:
            if is_print:
                INFO.logger.info('执行SQL:  ' + sql)
            self._cur.execute(sql)
            if state == "all":
                # 查询全部
                data = self.change_dict(self._cur.description, self._cur.fetchall())
            elif state == 'only':
                # 查询唯一数据
                data = self.change_dict(self._cur.description, self._cur.fetchall())
                if len(data) > 1:
                    raise AssertionError(f'唯一的数据查询结果不唯一，SQL{sql}')
                elif len(data) == 1:
                    data = data[0]
                else:
                    data = []
            else:
                # 查询单条
                data = self._cur.fetchone()
                data = self.change_dict(self._cur.description, data)[0]
            return data
        except AttributeError as error_data:
            ERROR.logger.error("数据库连接失败，失败原因 %s", error_data)
            raise

    def execute(self, sql: str):
        """
        更新 、 删除、 新增
        :param sql:
        :return:
        """
        try:
            # 使用 execute 操作 sql
            rows = self._cur.execute(sql)
            self._conn.commit()
            return rows
        except AttributeError as error:
            ERROR.logger.error("数据库连接失败，失败原因 %s", error)
            raise

    @staticmethod
    def change_dict(description: list, data: [tuple, list]):
        """
        转换返回的数据结构类型
        :param description:
        :param data:
        :return:
        """
        # if type(data) == list:
        #     转成元组列表
        # data = (data,)

        result_data = list()
        for item in data:
            temp = dict()
            for desc in description:
                temp[desc.name] = item[list(description).index(desc)]
            result_data.append(temp)
        return result_data


if __name__ == '__main__':
    test = RedShift()
    import time

    a = test.query("select * from warehouse.assets_detail where user_id=20221021 and currency='btc' and operation=1")
    print(a)
