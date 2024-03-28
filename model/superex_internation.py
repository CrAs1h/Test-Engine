# !/usr/bin/env python
# -*- coding: utf-8 -*-
from utils.database.mysql_control import SqlTools


class SuperexInternation:
	"""
	@ 基础数据库查询方法
	@ 此类方法由脚本[generate_model_file.py]生成，不允许新增或者修改
	@ 此类方法由脚本[generate_model_file.py]生成，不允许新增或者修改
	@ 此类方法由脚本[generate_model_file.py]生成，不允许新增或者修改
	"""

	@staticmethod
	@SqlTools.table_custom_condition
	def international(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_internation`.international"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def internationalold(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_internation`.internationalold"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def language(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_internation`.language"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def model(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_internation`.model"
		return sql


class SuperexInternationCustom:
	"""
	@ 自定义数据库查询方法
	@ 类方法由测试人员定义
	"""

	@staticmethod
	@SqlTools.custom_sql
	def filter_tb_name():
		pass


if __name__ == '__main__':
	test_base = SuperexInternation()
	test_custom = SuperexInternationCustom()
