# !/usr/bin/env python
# -*- coding: utf-8 -*-
from utils.database.mysql_control import SqlTools


class SuperexAdminBase:
	"""
	@ 基础数据库查询方法
	@ 此类方法由脚本[generate_model_file.py]生成，不允许新增或者修改
	@ 此类方法由脚本[generate_model_file.py]生成，不允许新增或者修改
	@ 此类方法由脚本[generate_model_file.py]生成，不允许新增或者修改
	"""

	@staticmethod
	@SqlTools.table_custom_condition
	def query_admin(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_admin`.admin"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def query_admin_menu(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_admin`.admin_menu"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def query_admin_menu_copy1(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_admin`.admin_menu_copy1"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def query_admin_menu_copy1_copy1(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_admin`.admin_menu_copy1_copy1"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def query_admin_role(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_admin`.admin_role"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def query_admin_role_menu(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_admin`.admin_role_menu"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def query_admin_user_role(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_admin`.admin_user_role"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def query_api_key(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_admin`.api_key"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def query_finance_admin(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_admin`.finance_admin"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def query_finance_menu(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_admin`.finance_menu"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def query_finance_menu_content(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_admin`.finance_menu_content"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def query_finance_role(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_admin`.finance_role"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def query_finance_role_menu(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_admin`.finance_role_menu"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def query_finance_user_role(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_admin`.finance_user_role"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def query_mailgun_email_image(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_admin`.mailgun_email_image"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def query_mailgun_email_sending_records(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_admin`.mailgun_email_sending_records"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def query_notification_message(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_admin`.notification_message"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def query_private_admin_menu(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_admin`.private_admin_menu"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def query_private_admin_role(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_admin`.private_admin_role"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def query_private_admin_role_menu(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_admin`.private_admin_role_menu"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def query_private_admin_user_role(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_admin`.private_admin_user_role"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def query_send_message_log(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_admin`.send_message_log"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def query_service_admin(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_admin`.service_admin"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def query_service_menu(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_admin`.service_menu"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def query_service_menu_content(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_admin`.service_menu_content"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def query_service_role(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_admin`.service_role"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def query_service_role_menu(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_admin`.service_role_menu"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def query_service_user_role(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_admin`.service_user_role"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def query_system_configure(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_admin`.system_configure"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def query_tenant(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_admin`.tenant"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def query_tenant_admin(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_admin`.tenant_admin"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def query_tenant_group(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_admin`.tenant_group"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def query_tenant_group_menu(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_admin`.tenant_group_menu"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def query_tenant_menu(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_admin`.tenant_menu"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def query_tenant_role(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_admin`.tenant_role"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def query_tenant_role_menu(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_admin`.tenant_role_menu"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def query_tenant_user_group(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_admin`.tenant_user_group"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def query_tenant_user_role(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_admin`.tenant_user_role"
		return sql


class SuperexAdminCustom:
	"""
	@ 自定义数据库查询方法
	@ 类方法由测试人员定义
	"""

	@staticmethod
	@SqlTools.custom_sql
	def filter_tb_name():
		pass


if __name__ == '__main__':
	test_base = SuperexAdminBase()
	test_custom = SuperexAdminCustom()
