from impala.dbapi import connect

from utils.logging.log_decorator import INFO, ERROR


class Impala:
    def __init__(self, database: str = 'dws'):
        self._conn = connect(
            host='192.168.66.131',
            port=21050,
            database=database,
            auth_mechanism='NOSASL'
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
        result_data = list()
        for item in data:
            temp = dict()
            for desc in description:
                temp[desc[0]] = item[list(description).index(desc)]
            result_data.append(temp)
        return result_data


if __name__ == '__main__':
    test = Impala()
    a = test.query("SELECT * FROM dws_user_transfer LIMIT 10")
    print(a)
