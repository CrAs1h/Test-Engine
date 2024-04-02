# !/usr/bin/env python
# -*- coding: utf-8 -*-
from utils.database.mysql_control import SqlTools


class SuperexSwap:
	"""
	@ 基础数据库查询方法
	@ 此类方法由脚本[generate_model_file.py]生成，不允许新增或者修改
	@ 此类方法由脚本[generate_model_file.py]生成，不允许新增或者修改
	@ 此类方法由脚本[generate_model_file.py]生成，不允许新增或者修改
	"""

	@staticmethod
	@SqlTools.table_custom_condition
	def swap_adjust_factor(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_swap`.swap_adjust_factor"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def swap_config(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_swap`.swap_config"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def swap_fund_rate_log(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_swap`.swap_fund_rate_log"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def swap_level_config(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_swap`.swap_level_config"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def swap_order(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_swap`.swap_order"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def swap_order_history(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_swap`.swap_order_history"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def swap_order_log(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_swap`.swap_order_log"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def swap_order_plan(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_swap`.swap_order_plan"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def swap_order_plan_history(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_swap`.swap_order_plan_history"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def swap_position(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_swap`.swap_position"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def swap_position_history(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_swap`.swap_position_history"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def swap_user_asset(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_swap`.swap_user_asset"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def swap_user_asset_log(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_swap`.swap_user_asset_log"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def swap_user_collect(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_swap`.swap_user_collect"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def swap_user_config(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_swap`.swap_user_config"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def swap_user_symbol_config(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_swap`.swap_user_symbol_config"
		return sql


class SuperexSwapCustom:
	"""
	@ 自定义数据库查询方法
	@ 类方法由测试人员定义
	"""

	@staticmethod
	@SqlTools.custom_sql
	def filter_tb_name():
		pass


if __name__ == '__main__':
	test_base = SuperexSwap()
	test_custom = SuperexSwapCustom()
