# !/usr/bin/env python
# -*- coding: utf-8 -*-
from utils.database.mysql_control import SqlTools


class SuperexUser:
	"""
	@ 基础数据库查询方法
	@ 此类方法由脚本[generate_model_file.py]生成，不允许新增或者修改
	@ 此类方法由脚本[generate_model_file.py]生成，不允许新增或者修改
	@ 此类方法由脚本[generate_model_file.py]生成，不允许新增或者修改
	"""

	@staticmethod
	@SqlTools.table_custom_condition
	def internal_message(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_user`.internal_message"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def internal_message_content(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_user`.internal_message_content"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def internal_message_log(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_user`.internal_message_log"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def internal_message_push_log(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_user`.internal_message_push_log"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def internal_message_status(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_user`.internal_message_status"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def undo_log(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_user`.undo_log"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def user(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_user`.user"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def user_ban_log(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_user`.user_ban_log"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def user_cancel_log(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_user`.user_cancel_log"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def user_config(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_user`.user_config"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def user_copy1(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_user`.user_copy1"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def user_device_info(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_user`.user_device_info"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def user_info(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_user`.user_info"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def user_login_log(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_user`.user_login_log"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def user_safe_log(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_user`.user_safe_log"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def vip_config(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_user`.vip_config"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def vip_level_log(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_user`.vip_level_log"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def wallet_authorization(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_user`.wallet_authorization"
		return sql


class SuperexUserCustom:
	"""
	@ 自定义数据库查询方法
	@ 类方法由测试人员定义
	"""

	@staticmethod
	@SqlTools.custom_sql
	def filter_tb_name():
		pass


if __name__ == '__main__':
	test_base = SuperexUser()
	test_custom = SuperexUserCustom()
