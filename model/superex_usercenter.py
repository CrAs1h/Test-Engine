# !/usr/bin/env python
# -*- coding: utf-8 -*-
from utils.database.mysql_control import SqlTools


class SuperexUsercenterBase:
	"""
	@ 基础数据库查询方法
	@ 此类方法由脚本[generate_model_file.py]生成，不允许新增或者修改
	@ 此类方法由脚本[generate_model_file.py]生成，不允许新增或者修改
	@ 此类方法由脚本[generate_model_file.py]生成，不允许新增或者修改
	"""

	@staticmethod
	@SqlTools.table_custom_condition
	def query_bank(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_usercenter`.bank"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def query_banner(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_usercenter`.banner"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def query_broker(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_usercenter`.broker"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def query_broker_level(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_usercenter`.broker_level"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def query_broker_menu(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_usercenter`.broker_menu"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def query_broker_move_log(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_usercenter`.broker_move_log"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def query_broker_path(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_usercenter`.broker_path"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def query_broker_rebate_history(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_usercenter`.broker_rebate_history"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def query_broker_super_order(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_usercenter`.broker_super_order"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def query_broker_super_position_config(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_usercenter`.broker_super_position_config"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def query_broker_super_rebate(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_usercenter`.broker_super_rebate"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def query_broker_super_rebate_detail(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_usercenter`.broker_super_rebate_detail"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def query_broker_super_rebate_history(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_usercenter`.broker_super_rebate_history"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def query_broker_swap_order(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_usercenter`.broker_swap_order"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def query_broker_swap_rebate(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_usercenter`.broker_swap_rebate"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def query_broker_swap_rebate_detail(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_usercenter`.broker_swap_rebate_detail"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def query_broker_swap_rebate_history(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_usercenter`.broker_swap_rebate_history"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def query_broker_user(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_usercenter`.broker_user"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def query_gift_config(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_usercenter`.gift_config"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def query_gift_invite(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_usercenter`.gift_invite"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def query_gift_log(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_usercenter`.gift_log"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def query_gift_register(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_usercenter`.gift_register"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def query_internal_message(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_usercenter`.internal_message"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def query_internal_message_content(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_usercenter`.internal_message_content"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def query_internal_message_log(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_usercenter`.internal_message_log"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def query_internal_message_push_log(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_usercenter`.internal_message_push_log"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def query_internal_message_status(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_usercenter`.internal_message_status"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def query_otc_merchant(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_usercenter`.otc_merchant"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def query_poster(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_usercenter`.poster"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def query_quick_area_config(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_usercenter`.quick_area_config"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def query_quick_area_title(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_usercenter`.quick_area_title"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def query_recommend_config(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_usercenter`.recommend_config"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def query_user(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_usercenter`.user"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def query_user_auth_config(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_usercenter`.user_auth_config"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def query_user_ban_log(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_usercenter`.user_ban_log"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def query_user_cancel_log(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_usercenter`.user_cancel_log"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def query_user_collect(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_usercenter`.user_collect"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def query_user_copy1(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_usercenter`.user_copy1"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def query_user_device(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_usercenter`.user_device"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def query_user_face_log(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_usercenter`.user_face_log"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def query_user_intermediate_auth(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_usercenter`.user_intermediate_auth"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def query_user_invitation(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_usercenter`.user_invitation"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def query_user_invitation_copy1(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_usercenter`.user_invitation_copy1"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def query_user_invitation_copy2(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_usercenter`.user_invitation_copy2"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def query_user_invitation_record(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_usercenter`.user_invitation_record"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def query_user_login_log(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_usercenter`.user_login_log"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def query_user_oauth(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_usercenter`.user_oauth"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def query_user_primary_auth(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_usercenter`.user_primary_auth"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def query_user_region_status(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_usercenter`.user_region_status"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def query_user_register_statistics(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_usercenter`.user_register_statistics"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def query_user_safe_log(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_usercenter`.user_safe_log"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def query_user_safe_operation_log(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_usercenter`.user_safe_operation_log"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def query_user_unique_email(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_usercenter`.user_unique_email"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def query_wallet_authorization(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_usercenter`.wallet_authorization"
		return sql


class SuperexUsercenterCustom:
	"""
	@ 自定义数据库查询方法
	@ 类方法由测试人员定义
	"""

	@staticmethod
	@SqlTools.custom_sql
	def filter_tb_name():
		pass


if __name__ == '__main__':
	test_base = SuperexUsercenterBase()
	test_custom = SuperexUsercenterCustom()
