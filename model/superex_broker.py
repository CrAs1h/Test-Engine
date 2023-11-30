# !/usr/bin/env python
# -*- coding: utf-8 -*-
from utils.database.mysql_control import SqlTools


class SuperexBrokerBase:
	"""
	@ 基础数据库查询方法
	@ 此类方法由脚本[generate_model_file.py]生成，不允许新增或者修改
	@ 此类方法由脚本[generate_model_file.py]生成，不允许新增或者修改
	@ 此类方法由脚本[generate_model_file.py]生成，不允许新增或者修改
	"""

	@staticmethod
	@SqlTools.table_custom_condition
	def query_broker(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_broker`.broker"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def query_broker_audit(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_broker`.broker_audit"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def query_broker_audit_history(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_broker`.broker_audit_history"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def query_broker_level_log(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_broker`.broker_level_log"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def query_broker_log(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_broker`.broker_log"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def query_broker_money_log(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_broker`.broker_money_log"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def query_channel(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_broker`.channel"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def query_correction(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_broker`.correction"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def query_correction_record(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_broker`.correction_record"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def query_normal_correction(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_broker`.normal_correction"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def query_normal_money_log(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_broker`.normal_money_log"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def query_normal_spot_record(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_broker`.normal_spot_record"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def query_normal_spot_reports_detail(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_broker`.normal_spot_reports_detail"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def query_normal_spot_reports_invitee_all(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_broker`.normal_spot_reports_invitee_all"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def query_normal_spot_reports_invitee_day(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_broker`.normal_spot_reports_invitee_day"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def query_normal_spot_reports_inviter_all(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_broker`.normal_spot_reports_inviter_all"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def query_normal_spot_reports_inviter_day(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_broker`.normal_spot_reports_inviter_day"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def query_normal_swap_record(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_broker`.normal_swap_record"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def query_normal_swap_reports_detail(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_broker`.normal_swap_reports_detail"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def query_normal_swap_reports_invitee_all(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_broker`.normal_swap_reports_invitee_all"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def query_normal_swap_reports_invitee_day(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_broker`.normal_swap_reports_invitee_day"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def query_normal_swap_reports_inviter_all(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_broker`.normal_swap_reports_inviter_all"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def query_normal_swap_reports_inviter_day(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_broker`.normal_swap_reports_inviter_day"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def query_normal_user_assets(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_broker`.normal_user_assets"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def query_spot_record(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_broker`.spot_record"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def query_spot_record_copy1(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_broker`.spot_record_copy1"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def query_spot_reports_broker_all(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_broker`.spot_reports_broker_all"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def query_spot_reports_broker_day(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_broker`.spot_reports_broker_day"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def query_spot_reports_detail(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_broker`.spot_reports_detail"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def query_spot_reports_user_all(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_broker`.spot_reports_user_all"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def query_spot_reports_user_day(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_broker`.spot_reports_user_day"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def query_spread_type(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_broker`.spread_type"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def query_spread_type_language(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_broker`.spread_type_language"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def query_swap_record(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_broker`.swap_record"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def query_swap_reports_broker_all(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_broker`.swap_reports_broker_all"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def query_swap_reports_broker_day(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_broker`.swap_reports_broker_day"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def query_swap_reports_detail(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_broker`.swap_reports_detail"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def query_swap_reports_user_all(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_broker`.swap_reports_user_all"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def query_swap_reports_user_day(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_broker`.swap_reports_user_day"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def query_undo_log(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_broker`.undo_log"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def query_user_assets(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_broker`.user_assets"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def query_user_invitation(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_broker`.user_invitation"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def query_user_invitation_config(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_broker`.user_invitation_config"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def query_user_invitation_profit(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_broker`.user_invitation_profit"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def query_user_invitation_record(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_broker`.user_invitation_record"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def query_user_money_log(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_broker`.user_money_log"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def query_user_reports_all(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_broker`.user_reports_all"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def query_user_reports_day(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_broker`.user_reports_day"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def query_vip_level(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_broker`.vip_level"
		return sql


class SuperexBrokerCustom:
	"""
	@ 自定义数据库查询方法
	@ 类方法由测试人员定义
	"""

	@staticmethod
	@SqlTools.custom_sql
	def filter_tb_name():
		pass


if __name__ == '__main__':
	test_base = SuperexBrokerBase()
	test_custom = SuperexBrokerCustom()
	a = test_base.query_broker()
	print(a)