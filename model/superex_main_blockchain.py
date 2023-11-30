# !/usr/bin/env python
# -*- coding: utf-8 -*-
from utils.database.mysql_control import SqlTools


class SuperexMainBlockchainBase:
	"""
	@ 基础数据库查询方法
	@ 此类方法由脚本[generate_model_file.py]生成，不允许新增或者修改
	@ 此类方法由脚本[generate_model_file.py]生成，不允许新增或者修改
	@ 此类方法由脚本[generate_model_file.py]生成，不允许新增或者修改
	"""

	@staticmethod
	@SqlTools.table_custom_condition
	def query_blockchain(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_main_blockchain`.blockchain"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def query_blockchain_category(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_main_blockchain`.blockchain_category"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def query_blockchain_monitor_address(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_main_blockchain`.blockchain_monitor_address"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def query_blockchain_node(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_main_blockchain`.blockchain_node"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def query_blockchain_protocol(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_main_blockchain`.blockchain_protocol"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def query_blockchain_signature(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_main_blockchain`.blockchain_signature"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def query_blockchain_token(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_main_blockchain`.blockchain_token"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def query_blockchain_webhook(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_main_blockchain`.blockchain_webhook"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def query_blockchain_webhook_history(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_main_blockchain`.blockchain_webhook_history"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def query_init(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_main_blockchain`.init"
		return sql


class SuperexMainBlockchainCustom:
	"""
	@ 自定义数据库查询方法
	@ 类方法由测试人员定义
	"""

	@staticmethod
	@SqlTools.custom_sql
	def filter_tb_name():
		pass


if __name__ == '__main__':
	test_base = SuperexMainBlockchainBase()
	test_custom = SuperexMainBlockchainCustom()
