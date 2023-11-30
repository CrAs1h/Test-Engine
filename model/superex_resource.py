# !/usr/bin/env python
# -*- coding: utf-8 -*-
from utils.database.mysql_control import SqlTools


class SuperexResourceBase:
	"""
	@ 基础数据库查询方法
	@ 此类方法由脚本[generate_model_file.py]生成，不允许新增或者修改
	@ 此类方法由脚本[generate_model_file.py]生成，不允许新增或者修改
	@ 此类方法由脚本[generate_model_file.py]生成，不允许新增或者修改
	"""

	@staticmethod
	@SqlTools.table_custom_condition
	def query_activity_award_log(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_resource`.activity_award_log"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def query_activity_config(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_resource`.activity_config"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def query_activity_inviter_trade_num(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_resource`.activity_inviter_trade_num"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def query_activity_inviter_trade_total(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_resource`.activity_inviter_trade_total"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def query_activity_inviter_trade_total_copy1(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_resource`.activity_inviter_trade_total_copy1"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def query_activity_rules(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_resource`.activity_rules"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def query_activity_task_config(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_resource`.activity_task_config"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def query_activity_task_data(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_resource`.activity_task_data"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def query_activity_task_push(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_resource`.activity_task_push"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def query_activity_user_rewards(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_resource`.activity_user_rewards"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def query_activity_user_rewards_copy1(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_resource`.activity_user_rewards_copy1"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def query_activity_user_rewards_log(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_resource`.activity_user_rewards_log"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def query_activity_user_rewards_log_copy1(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_resource`.activity_user_rewards_log_copy1"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def query_app_version(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_resource`.app_version"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def query_app_version_description(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_resource`.app_version_description"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def query_banner(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_resource`.banner"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def query_college_article(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_resource`.college_article"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def query_college_article_category(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_resource`.college_article_category"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def query_college_language(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_resource`.college_language"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def query_college_video(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_resource`.college_video"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def query_contact(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_resource`.contact"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def query_currency_info(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_resource`.currency_info"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def query_currency_info_content(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_resource`.currency_info_content"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def query_dao_area(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_resource`.dao_area"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def query_dao_member(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_resource`.dao_member"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def query_dao_member_contact(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_resource`.dao_member_contact"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def query_dao_member_profile(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_resource`.dao_member_profile"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def query_draw_config(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_resource`.draw_config"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def query_draw_prize(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_resource`.draw_prize"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def query_draw_prize_detail(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_resource`.draw_prize_detail"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def query_draw_rules(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_resource`.draw_rules"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def query_draw_user_detail(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_resource`.draw_user_detail"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def query_draw_user_log(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_resource`.draw_user_log"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def query_draw_user_total(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_resource`.draw_user_total"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def query_event_award_config(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_resource`.event_award_config"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def query_event_config(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_resource`.event_config"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def query_event_language_config(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_resource`.event_language_config"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def query_event_notice_config(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_resource`.event_notice_config"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def query_guide(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_resource`.guide"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def query_guide_info(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_resource`.guide_info"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def query_link_address(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_resource`.link_address"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def query_link_address_language(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_resource`.link_address_language"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def query_notice_language_config(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_resource`.notice_language_config"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def query_popup_config(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_resource`.popup_config"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def query_popup_content(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_resource`.popup_content"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def query_popup_direction(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_resource`.popup_direction"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def query_sign_config(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_resource`.sign_config"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def query_sign_config_rule(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_resource`.sign_config_rule"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def query_sign_countersign(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_resource`.sign_countersign"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def query_sign_draw_data(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_resource`.sign_draw_data"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def query_sign_reward_config(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_resource`.sign_reward_config"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def query_sign_user(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_resource`.sign_user"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def query_sign_user_log(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_resource`.sign_user_log"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def query_sign_user_reward(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_resource`.sign_user_reward"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def query_system_image(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_resource`.system_image"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def query_user_coupon(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_resource`.user_coupon"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def query_user_coupon_log(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_resource`.user_coupon_log"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def query_user_coupon_rule(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_resource`.user_coupon_rule"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def query_web_banner(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_resource`.web_banner"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def query_web_banner_language(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_resource`.web_banner_language"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def query_worldcup_bet(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_resource`.worldcup_bet"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def query_worldcup_config(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_resource`.worldcup_config"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def query_worldcup_config_content(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_resource`.worldcup_config_content"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def query_worldcup_game_config(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_resource`.worldcup_game_config"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def query_worldcup_statistics(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_resource`.worldcup_statistics"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def query_worldcup_team(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_resource`.worldcup_team"
		return sql


class SuperexResourceCustom:
	"""
	@ 自定义数据库查询方法
	@ 类方法由测试人员定义
	"""

	@staticmethod
	@SqlTools.custom_sql
	def filter_tb_name():
		pass


if __name__ == '__main__':
	test_base = SuperexResourceBase()
	test_custom = SuperexResourceCustom()
