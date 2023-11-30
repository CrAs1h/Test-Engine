# !/usr/bin/env python
# -*- coding: utf-8 -*-
from utils.database.mysql_control import SqlTools


class SuperexMakeBase:
	"""
	@ 基础数据库查询方法
	@ 此类方法由脚本[generate_model_file.py]生成，不允许新增或者修改
	@ 此类方法由脚本[generate_model_file.py]生成，不允许新增或者修改
	@ 此类方法由脚本[generate_model_file.py]生成，不允许新增或者修改
	"""

	@staticmethod
	@SqlTools.table_custom_condition
	def query_spot_index(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_make`.spot_index"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def query_spot_maker(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_make`.spot_maker"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def query_spot_platform(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_make`.spot_platform"
		return sql


class SuperexMakeCustom:
	"""
	@ 自定义数据库查询方法
	@ 类方法由测试人员定义
	"""

	@staticmethod
	@SqlTools.custom_sql
	def filter_tb_name():
		pass


if __name__ == '__main__':
	test_base = SuperexMakeBase()
	test_custom = SuperexMakeCustom()
