# !/usr/bin/env python
# -*- coding: utf-8 -*-
from utils.database.mysql_control import SqlTools


class SuperexFreeTrade:
	"""
	@ 基础数据库查询方法
	@ 此类方法由脚本[generate_model_file.py]生成，不允许新增或者修改
	@ 此类方法由脚本[generate_model_file.py]生成，不允许新增或者修改
	@ 此类方法由脚本[generate_model_file.py]生成，不允许新增或者修改
	"""

	@staticmethod
	@SqlTools.table_custom_condition
	def admin_address(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_free_trade`.admin_address"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def chain(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_free_trade`.chain"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def chain_trade_config(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_free_trade`.chain_trade_config"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def chain_transfer_order(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_free_trade`.chain_transfer_order"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def chain_withdraw_collect_order(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_free_trade`.chain_withdraw_collect_order"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def currency(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_free_trade`.currency"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def currency_address_info(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_free_trade`.currency_address_info"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def currency_gas_config(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_free_trade`.currency_gas_config"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def currency_info(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_free_trade`.currency_info"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def currency_info_content(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_free_trade`.currency_info_content"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def currency_operation_log(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_free_trade`.currency_operation_log"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def currency_trade_config(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_free_trade`.currency_trade_config"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def down_config(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_free_trade`.down_config"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def global_config(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_free_trade`.global_config"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def internal_transfer_config(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_free_trade`.internal_transfer_config"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def internal_transfer_order(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_free_trade`.internal_transfer_order"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def intra_platform_withdrawal(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_free_trade`.intra_platform_withdrawal"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def memo(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_free_trade`.memo"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def memo_log(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_free_trade`.memo_log"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def memo_week_statistics(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_free_trade`.memo_week_statistics"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def share_profit_config(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_free_trade`.share_profit_config"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def share_profit_order(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_free_trade`.share_profit_order"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def special_config(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_free_trade`.special_config"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def spot_finance_record(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_free_trade`.spot_finance_record"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def spot_order(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_free_trade`.spot_order"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def spot_order_record(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_free_trade`.spot_order_record"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def spot_user_assets(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_free_trade`.spot_user_assets"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def test(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_free_trade`.test"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def test1(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_free_trade`.test1"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def up_fee_record(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_free_trade`.up_fee_record"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def user_charge_address(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_free_trade`.user_charge_address"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def user_collect(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_free_trade`.user_collect"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def user_config(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_free_trade`.user_config"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def user_recharge_notes(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_free_trade`.user_recharge_notes"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def user_trade_ban(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_free_trade`.user_trade_ban"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def user_withdraw_address(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_free_trade`.user_withdraw_address"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def wallet_address_assets(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_free_trade`.wallet_address_assets"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def wallet_gas_order(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_free_trade`.wallet_gas_order"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def wallet_global_config(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_free_trade`.wallet_global_config"
		return sql


class SuperexFreeTradeCustom:
	"""
	@ 自定义数据库查询方法
	@ 类方法由测试人员定义
	"""

	@staticmethod
	@SqlTools.custom_sql
	def filter_tb_name():
		pass


if __name__ == '__main__':
	test_base = SuperexFreeTrade()
	test_custom = SuperexFreeTradeCustom()
