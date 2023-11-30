# !/usr/bin/env python
# -*- coding: utf-8 -*-
from utils.database.mysql_control import SqlTools


class SuperexOtcBase:
	"""
	@ 基础数据库查询方法
	@ 此类方法由脚本[generate_model_file.py]生成，不允许新增或者修改
	@ 此类方法由脚本[generate_model_file.py]生成，不允许新增或者修改
	@ 此类方法由脚本[generate_model_file.py]生成，不允许新增或者修改
	"""

	@staticmethod
	@SqlTools.table_custom_condition
	def query_otc_ad(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_otc`.otc_ad"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def query_otc_appeal(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_otc`.otc_appeal"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def query_otc_config_system(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_otc`.otc_config_system"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def query_otc_finance_record(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_otc`.otc_finance_record"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def query_otc_market_rate(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_otc`.otc_market_rate"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def query_otc_merchant(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_otc`.otc_merchant"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def query_otc_merchant_apply(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_otc`.otc_merchant_apply"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def query_otc_merchant_asterisk(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_otc`.otc_merchant_asterisk"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def query_otc_merchant_remove(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_otc`.otc_merchant_remove"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def query_otc_order(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_otc`.otc_order"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def query_otc_order_detail(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_otc`.otc_order_detail"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def query_otc_payment(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_otc`.otc_payment"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def query_otc_payment_field(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_otc`.otc_payment_field"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def query_otc_payment_international(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_otc`.otc_payment_international"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def query_otc_rule_exchange_currency(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_otc`.otc_rule_exchange_currency"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def query_otc_rule_exchange_fiat(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_otc`.otc_rule_exchange_fiat"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def query_otc_rule_punish(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_otc`.otc_rule_punish"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def query_otc_rule_transaction(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_otc`.otc_rule_transaction"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def query_otc_rule_transaction_tn(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_otc`.otc_rule_transaction_tn"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def query_otc_rule_transfer(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_otc`.otc_rule_transfer"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def query_otc_socket_message(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_otc`.otc_socket_message"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def query_otc_socket_message_mark(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_otc`.otc_socket_message_mark"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def query_otc_transfer_order(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_otc`.otc_transfer_order"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def query_otc_user_assets(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_otc`.otc_user_assets"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def query_otc_user_auth(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_otc`.otc_user_auth"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def query_otc_user_auth_config(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_otc`.otc_user_auth_config"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def query_otc_user_auth_config_log(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_otc`.otc_user_auth_config_log"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def query_otc_user_auth_log(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_otc`.otc_user_auth_log"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def query_otc_user_data(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_otc`.otc_user_data"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def query_otc_user_face_log(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_otc`.otc_user_face_log"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def query_otc_user_favorability(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_otc`.otc_user_favorability"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def query_otc_user_payment(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_otc`.otc_user_payment"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def query_third_supplier_api_config(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_otc`.third_supplier_api_config"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def query_third_supplier_config(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_otc`.third_supplier_config"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def query_third_supplier_currency(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_otc`.third_supplier_currency"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def query_third_supplier_currency_chain(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_otc`.third_supplier_currency_chain"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def query_third_supplier_fiat(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_otc`.third_supplier_fiat"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def query_third_supplier_payment(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_otc`.third_supplier_payment"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def query_third_supplier_ref(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_otc`.third_supplier_ref"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def query_undo_log(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_otc`.undo_log"
		return sql


class SuperexOtcCustom:
	"""
	@ 自定义数据库查询方法
	@ 类方法由测试人员定义
	"""

	@staticmethod
	@SqlTools.custom_sql
	def filter_tb_name():
		pass


if __name__ == '__main__':
	test_base = SuperexOtcBase()
	test_custom = SuperexOtcCustom()
