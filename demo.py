# _*_ coding: utf-8 _*_
# Time:     2023/9/21 15:11
# Author:   Otter.Lin
# Describe:
from bson import Decimal128
from datetime import datetime

from utils.database.mysql_control import MysqlDB
from utils.database.mongo_control import MongoDB
from utils.context_function.time import TimeUtils


_db = MysqlDB()
_t = TimeUtils()
current_time = _t.get_current_datetime('s')


print(current_time[:-5]+"00:00")