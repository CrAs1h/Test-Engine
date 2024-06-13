# !/usr/bin/env python
# -*- coding: utf-8 -*-
from utils.database.mysql_control import SqlTools


class SuperexAsset:
	"""
	@ 基础数据库查询方法
	@ 此类方法由脚本[generate_model_file.py]生成，不允许新增或者修改
	@ 此类方法由脚本[generate_model_file.py]生成，不允许新增或者修改
	@ 此类方法由脚本[generate_model_file.py]生成，不允许新增或者修改
	"""

	@staticmethod
	@SqlTools.table_custom_condition
	def asset_api_key(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_asset`.asset_api_key"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def asset_initial_capital(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_asset`.asset_initial_capital"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def asset_initial_capital_log(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_asset`.asset_initial_capital_log"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def asset_statement(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_asset`.asset_statement"
		return sql


class SuperexAssetCustom:
	"""
	@ 自定义数据库查询方法
	@ 类方法由测试人员定义
	"""

	@staticmethod
	@SqlTools.custom_sql
	def filter_tb_name():
		pass


if __name__ == '__main__':
	test_base = SuperexAsset()
	test_custom = SuperexAssetCustom()
