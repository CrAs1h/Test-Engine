# _*_ coding: utf-8 _*_
# Time:     2023/9/11 17:49
# Author:   Otter.Lin
# Describe:
from utils.database.mysql_control import MysqlDB
from random import randint, uniform

db = MysqlDB()
# 造數據
# for _ in range(1, 2000):
#     db.execute(f"insert into superex_finance.apr_trend "
#                f"set base_apr={uniform(0, 15)},award_apr={uniform(0, 15)},"
#                f"create_time='2023-09-10 11:56:00',update_time='2023-09-10 11:56:00'")

# 斷言數據
a = ("select avg(base_apr+award_apr) from superex_finance.apr_trend "
     "where create_time>='2023-09-10 00:00:00' and create_time<'2023-09-10 23:59:59'")
b= db.query(a)
print(b)