#!/usr/bin/env python
# -*- coding: utf-8 -*-
import os

import pymysql

from utils import config


class GenerateModelFile:
    """
    创建数据模型方法类文件，通常有数据库添加的时候需要执行
    不要更改此文件的执行目录
    """

    def __init__(self):
        self.host = config.mysql_db.host
        self.username = config.mysql_db.user
        self.password = config.mysql_db.password

        self.conn = pymysql.connect(
            host=self.host,
            user=self.username,
            password=self.password,
            charset='utf8'
        )

    def export(self):
        cur = self.conn.cursor()
        cur.execute('SHOW DATABASES')

        # 遍历所有数据库
        for database in cur.fetchall():

            database_name = database[0]
            if database_name not in ['information_schema', 'mysql', 'sys', 'nacos_config', 'xxl_job',
                                     'performance_schema']:
                file_name = '../../model/' + str(database_name) + '.py'

                if os.path.exists(file_name):
                    continue
                else:
                    print('开始创建>>%s' % database_name)

                f = open(file_name, 'w', encoding="utf-8")
                f.write("# !/usr/bin/env python\n")
                f.write("# -*- coding: utf-8 -*-\n")
                f.write("from utils.database.mysql_control import SqlTools\n\n\n")
                class_name = ""
                db_name = [str(t).capitalize() for t in database_name.split("_")]
                for temp in db_name:
                    class_name += temp
                f.write(f"class {class_name}Base:\n")
                f.write('\t"""\n')
                f.write('\t@ 基础数据库查询方法\n')
                f.write('\t@ 此类方法由脚本[generate_model_file.py]生成，不允许新增或者修改\n')
                f.write('\t@ 此类方法由脚本[generate_model_file.py]生成，不允许新增或者修改\n')
                f.write('\t@ 此类方法由脚本[generate_model_file.py]生成，不允许新增或者修改\n')
                f.write('\t"""\n')

                tb_conn = pymysql.connect(host=self.host, user=self.username, password=self.password, charset='utf8',
                                          db=database_name)
                tb_cur = tb_conn.cursor()
                tb_cur.execute("show tables")

                for tb_name in tb_cur.fetchall():
                    tb_name = tb_name[0]
                    if tb_name not in []:
                        f.write("\n\t@staticmethod\n")
                        f.write("\t@SqlTools.table_custom_condition\n")
                        f.write(f"\tdef query_{tb_name}(*args, **kwargs):\n")
                        f.write('\t\t"""\n')
                        f.write('\t\t:return:\n')
                        f.write('\t\t"""\n')
                        f.write(f'\t\tsql = "select * from `{database_name}`.{tb_name}"\n')
                        f.write('\t\treturn sql\n')

                # 底部
                f.write(f"\n\nclass {class_name}Custom:\n")
                f.write('\t"""\n')
                f.write('\t@ 自定义数据库查询方法\n')
                f.write('\t@ 类方法由测试人员定义\n')
                f.write('\t"""\n')
                f.write("\n\t@staticmethod\n")
                f.write("\t@SqlTools.custom_sql\n")
                f.write("\tdef filter_tb_name():\n")
                f.write("\t\tpass\n\n\n")
                f.write("if __name__ == '__main__':\n")
                f.write(f"\ttest_base = {class_name}Base()\n")
                f.write(f"\ttest_custom = {class_name}Custom()\n")
                f.close()
                tb_conn.close()

    def run(self):
        self.export()


if __name__ == '__main__':
    test = GenerateModelFile()
    test.run()
