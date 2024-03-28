# !/usr/bin/env python
# -*- coding: utf-8 -*-
from utils.database.mysql_control import SqlTools


class SuperexSpot:
	"""
	@ 基础数据库查询方法
	@ 此类方法由脚本[generate_model_file.py]生成，不允许新增或者修改
	@ 此类方法由脚本[generate_model_file.py]生成，不允许新增或者修改
	@ 此类方法由脚本[generate_model_file.py]生成，不允许新增或者修改
	"""

	@staticmethod
	@SqlTools.table_custom_condition
	def spot_config(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_spot`.spot_config"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def spot_level_config(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_spot`.spot_level_config"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def spot_order(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_spot`.spot_order"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def spot_order_history(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_spot`.spot_order_history"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def spot_order_log(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_spot`.spot_order_log"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def spot_system_config(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_spot`.spot_system_config"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def spot_user_asset(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_spot`.spot_user_asset"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def spot_user_asset_frozen_log(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_spot`.spot_user_asset_frozen_log"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def spot_user_asset_log(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_spot`.spot_user_asset_log"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def spot_user_collect(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_spot`.spot_user_collect"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def spot_user_config(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_spot`.spot_user_config"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def spot_whitelist(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_spot`.spot_whitelist"
		return sql


class SuperexSpotCustom:
	"""
	@ 自定义数据库查询方法
	@ 类方法由测试人员定义
	"""

	@staticmethod
	@SqlTools.custom_sql
	def filter_tb_name():
		pass


if __name__ == '__main__':
	test_base = SuperexSpot()
	test_custom = SuperexSpotCustom()
