# !/usr/bin/env python
# -*- coding: utf-8 -*-
from utils.database.mysql_control import SqlTools


class SuperexBasicsNew:
	"""
	@ 基础数据库查询方法
	@ 此类方法由脚本[generate_model_file.py]生成，不允许新增或者修改
	@ 此类方法由脚本[generate_model_file.py]生成，不允许新增或者修改
	@ 此类方法由脚本[generate_model_file.py]生成，不允许新增或者修改
	"""

	@staticmethod
	@SqlTools.table_custom_condition
	def area(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_basics_new`.area"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def area_bak(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_basics_new`.area_bak"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def area_bak2(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_basics_new`.area_bak2"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def area_currency(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_basics_new`.area_currency"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def area_currency_bak(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_basics_new`.area_currency_bak"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def area_currency_baknew(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_basics_new`.area_currency_baknew"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def email_log(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_basics_new`.email_log"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def email_template(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_basics_new`.email_template"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def file_reusable(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_basics_new`.file_reusable"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def file_upload_log(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_basics_new`.file_upload_log"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def international(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_basics_new`.international"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def international_temp(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_basics_new`.international_temp"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def international_template(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_basics_new`.international_template"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def language(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_basics_new`.language"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def payment(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_basics_new`.payment"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def payment_fiat(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_basics_new`.payment_fiat"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def payment_field(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_basics_new`.payment_field"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def payment_intl(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_basics_new`.payment_intl"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def phone_model(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_basics_new`.phone_model"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def sms_config(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_basics_new`.sms_config"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def sms_log(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_basics_new`.sms_log"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def sms_log_statistics(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_basics_new`.sms_log_statistics"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def sms_register_config(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_basics_new`.sms_register_config"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def sms_supplier(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_basics_new`.sms_supplier"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def sms_supplier_language(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_basics_new`.sms_supplier_language"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def sms_supplier_language_copy2(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_basics_new`.sms_supplier_language_copy2"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def sms_template(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_basics_new`.sms_template"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def temp_fanyi(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_basics_new`.temp_fanyi"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def verify_sms_template(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_basics_new`.verify_sms_template"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def verify_sms_template_copy1(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_basics_new`.verify_sms_template_copy1"
		return sql


class SuperexBasicsNewCustom:
	"""
	@ 自定义数据库查询方法
	@ 类方法由测试人员定义
	"""

	@staticmethod
	@SqlTools.custom_sql
	def filter_tb_name():
		pass


if __name__ == '__main__':
	test_base = SuperexBasicsNew()
	test_custom = SuperexBasicsNewCustom()
