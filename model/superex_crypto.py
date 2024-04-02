# !/usr/bin/env python
# -*- coding: utf-8 -*-
from utils.database.mysql_control import SqlTools


class SuperexCrypto:
	"""
	@ 基础数据库查询方法
	@ 此类方法由脚本[generate_model_file.py]生成，不允许新增或者修改
	@ 此类方法由脚本[generate_model_file.py]生成，不允许新增或者修改
	@ 此类方法由脚本[generate_model_file.py]生成，不允许新增或者修改
	"""

	@staticmethod
	@SqlTools.table_custom_condition
	def crypto_adjust_factor(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_crypto`.crypto_adjust_factor"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def crypto_config(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_crypto`.crypto_config"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def crypto_finance_log(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_crypto`.crypto_finance_log"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def crypto_fund_rate_log(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_crypto`.crypto_fund_rate_log"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def crypto_maker(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_crypto`.crypto_maker"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def crypto_market(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_crypto`.crypto_market"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def crypto_order(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_crypto`.crypto_order"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def crypto_order_log(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_crypto`.crypto_order_log"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def crypto_order_plan(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_crypto`.crypto_order_plan"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def crypto_position(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_crypto`.crypto_position"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def crypto_rate_level(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_crypto`.crypto_rate_level"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def crypto_user(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_crypto`.crypto_user"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def crypto_user_asset(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_crypto`.crypto_user_asset"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def crypto_user_config(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_crypto`.crypto_user_config"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def undo_log(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_crypto`.undo_log"
		return sql


class SuperexCryptoCustom:
	"""
	@ 自定义数据库查询方法
	@ 类方法由测试人员定义
	"""

	@staticmethod
	@SqlTools.custom_sql
	def filter_tb_name():
		pass


if __name__ == '__main__':
	test_base = SuperexCrypto()
	test_custom = SuperexCryptoCustom()
