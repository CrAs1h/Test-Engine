# !/usr/bin/env python
# -*- coding: utf-8 -*-
from utils.database.mysql_control import SqlTools


class SuperexFinanceBase:
	"""
	@ 基础数据库查询方法
	@ 此类方法由脚本[generate_model_file.py]生成，不允许新增或者修改
	@ 此类方法由脚本[generate_model_file.py]生成，不允许新增或者修改
	@ 此类方法由脚本[generate_model_file.py]生成，不允许新增或者修改
	"""

	@staticmethod
	@SqlTools.table_custom_condition
	def query_account(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_finance`.account"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def query_account_transaction(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_finance`.account_transaction"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def query_apr_trend(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_finance`.apr_trend"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def query_apr_trend_daily(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_finance`.apr_trend_daily"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def query_banner(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_finance`.banner"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def query_deposit(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_finance`.deposit"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def query_deposit_purchase(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_finance`.deposit_purchase"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def query_deposit_redemption(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_finance`.deposit_redemption"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def query_entrance(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_finance`.entrance"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def query_faq(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_finance`.faq"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def query_faq_main(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_finance`.faq_main"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def query_loan(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_finance`.loan"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def query_loan_interest_log(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_finance`.loan_interest_log"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def query_loan_log(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_finance`.loan_log"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def query_platform_account(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_finance`.platform_account"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def query_platform_account_memos(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_finance`.platform_account_memos"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def query_platform_account_transaction(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_finance`.platform_account_transaction"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def query_platform_interest_difference(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_finance`.platform_interest_difference"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def query_platform_interest_flat(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_finance`.platform_interest_flat"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def query_platform_principal_flat(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_finance`.platform_principal_flat"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def query_platform_statistics_capital(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_finance`.platform_statistics_capital"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def query_platform_statistics_deposit(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_finance`.platform_statistics_deposit"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def query_platform_statistics_product(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_finance`.platform_statistics_product"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def query_platform_user_profit(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_finance`.platform_user_profit"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def query_product(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_finance`.product"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def query_product_apr(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_finance`.product_apr"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def query_product_currency(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_finance`.product_currency"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def query_product_quota(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_finance`.product_quota"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def query_special_user(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_finance`.special_user"
		return sql


class SuperexFinanceCustom:
	"""
	@ 自定义数据库查询方法
	@ 类方法由测试人员定义
	"""

	@staticmethod
	@SqlTools.custom_sql
	def filter_tb_name():
		pass


if __name__ == '__main__':
	test_base = SuperexFinanceBase()
	test_custom = SuperexFinanceCustom()
