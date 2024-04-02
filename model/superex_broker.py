# !/usr/bin/env python
# -*- coding: utf-8 -*-
from utils.database.mysql_control import SqlTools


class SuperexBroker:
<<<<<<< HEAD
    """
    @ 基础数据库查询方法
    @ 此类方法由脚本[generate_model_file.py]生成，不允许新增或者修改
    @ 此类方法由脚本[generate_model_file.py]生成，不允许新增或者修改
    @ 此类方法由脚本[generate_model_file.py]生成，不允许新增或者修改
    """

    @staticmethod
    @SqlTools.table_custom_condition
    def broker(*args, **kwargs):
        """
        :return:
        """
        sql = "select * from `superex_broker`.broker"
        return sql

    @staticmethod
    @SqlTools.table_custom_condition
    def broker_audit(*args, **kwargs):
        """
        :return:
        """
        sql = "select * from `superex_broker`.broker_audit"
        return sql

    @staticmethod
    @SqlTools.table_custom_condition
    def broker_audit_history(*args, **kwargs):
        """
        :return:
        """
        sql = "select * from `superex_broker`.broker_audit_history"
        return sql

    @staticmethod
    @SqlTools.table_custom_condition
    def broker_level_log(*args, **kwargs):
        """
        :return:
        """
        sql = "select * from `superex_broker`.broker_level_log"
        return sql

    @staticmethod
    @SqlTools.table_custom_condition
    def broker_log(*args, **kwargs):
        """
        :return:
        """
        sql = "select * from `superex_broker`.broker_log"
        return sql

    @staticmethod
    @SqlTools.table_custom_condition
    def broker_money_log(*args, **kwargs):
        """
        :return:
        """
        sql = "select * from `superex_broker`.broker_money_log"
        return sql

    @staticmethod
    @SqlTools.table_custom_condition
    def channel(*args, **kwargs):
        """
        :return:
        """
        sql = "select * from `superex_broker`.channel"
        return sql

    @staticmethod
    @SqlTools.table_custom_condition
    def correction(*args, **kwargs):
        """
        :return:
        """
        sql = "select * from `superex_broker`.correction"
        return sql

    @staticmethod
    @SqlTools.table_custom_condition
    def correction_detail(*args, **kwargs):
        """
        :return:
        """
        sql = "select * from `superex_broker`.correction_detail"
        return sql

    @staticmethod
    @SqlTools.table_custom_condition
    def correction_record(*args, **kwargs):
        """
        :return:
        """
        sql = "select * from `superex_broker`.correction_record"
        return sql

    @staticmethod
    @SqlTools.table_custom_condition
    def normal_correction(*args, **kwargs):
        """
        :return:
        """
        sql = "select * from `superex_broker`.normal_correction"
        return sql

    @staticmethod
    @SqlTools.table_custom_condition
    def normal_money_log(*args, **kwargs):
        """
        :return:
        """
        sql = "select * from `superex_broker`.normal_money_log"
        return sql

    @staticmethod
    @SqlTools.table_custom_condition
    def normal_spot_record(*args, **kwargs):
        """
        :return:
        """
        sql = "select * from `superex_broker`.normal_spot_record"
        return sql

    @staticmethod
    @SqlTools.table_custom_condition
    def normal_spot_reports_detail(*args, **kwargs):
        """
        :return:
        """
        sql = "select * from `superex_broker`.normal_spot_reports_detail"
        return sql

    @staticmethod
    @SqlTools.table_custom_condition
    def normal_spot_reports_invitee_all(*args, **kwargs):
        """
        :return:
        """
        sql = "select * from `superex_broker`.normal_spot_reports_invitee_all"
        return sql

    @staticmethod
    @SqlTools.table_custom_condition
    def normal_spot_reports_invitee_day(*args, **kwargs):
        """
        :return:
        """
        sql = "select * from `superex_broker`.normal_spot_reports_invitee_day"
        return sql

    @staticmethod
    @SqlTools.table_custom_condition
    def normal_spot_reports_inviter_all(*args, **kwargs):
        """
        :return:
        """
        sql = "select * from `superex_broker`.normal_spot_reports_inviter_all"
        return sql

    @staticmethod
    @SqlTools.table_custom_condition
    def normal_spot_reports_inviter_day(*args, **kwargs):
        """
        :return:
        """
        sql = "select * from `superex_broker`.normal_spot_reports_inviter_day"
        return sql

    @staticmethod
    @SqlTools.table_custom_condition
    def normal_swap_record(*args, **kwargs):
        """
        :return:
        """
        sql = "select * from `superex_broker`.normal_swap_record"
        return sql

    @staticmethod
    @SqlTools.table_custom_condition
    def normal_swap_reports_detail(*args, **kwargs):
        """
        :return:
        """
        sql = "select * from `superex_broker`.normal_swap_reports_detail"
        return sql

    @staticmethod
    @SqlTools.table_custom_condition
    def normal_swap_reports_invitee_all(*args, **kwargs):
        """
        :return:
        """
        sql = "select * from `superex_broker`.normal_swap_reports_invitee_all"
        return sql

    @staticmethod
    @SqlTools.table_custom_condition
    def normal_swap_reports_invitee_day(*args, **kwargs):
        """
        :return:
        """
        sql = "select * from `superex_broker`.normal_swap_reports_invitee_day"
        return sql

    @staticmethod
    @SqlTools.table_custom_condition
    def normal_swap_reports_inviter_all(*args, **kwargs):
        """
        :return:
        """
        sql = "select * from `superex_broker`.normal_swap_reports_inviter_all"
        return sql

    @staticmethod
    @SqlTools.table_custom_condition
    def normal_swap_reports_inviter_day(*args, **kwargs):
        """
        :return:
        """
        sql = "select * from `superex_broker`.normal_swap_reports_inviter_day"
        return sql

    @staticmethod
    @SqlTools.table_custom_condition
    def normal_user_assets(*args, **kwargs):
        """
        :return:
        """
        sql = "select * from `superex_broker`.normal_user_assets"
        return sql

    @staticmethod
    @SqlTools.table_custom_condition
    def point_config(*args, **kwargs):
        """
        :return:
        """
        sql = "select * from `superex_broker`.point_config"
        return sql

    @staticmethod
    @SqlTools.table_custom_condition
    def point_deal_amount_all(*args, **kwargs):
        """
        :return:
        """
        sql = "select * from `superex_broker`.point_deal_amount_all"
        return sql

    @staticmethod
    @SqlTools.table_custom_condition
    def point_draw(*args, **kwargs):
        """
        :return:
        """
        sql = "select * from `superex_broker`.point_draw"
        return sql

    @staticmethod
    @SqlTools.table_custom_condition
    def point_invitation_config(*args, **kwargs):
        """
        :return:
        """
        sql = "select * from `superex_broker`.point_invitation_config"
        return sql

    @staticmethod
    @SqlTools.table_custom_condition
    def point_level(*args, **kwargs):
        """
        :return:
        """
        sql = "select * from `superex_broker`.point_level"
        return sql

    @staticmethod
    @SqlTools.table_custom_condition
    def point_log(*args, **kwargs):
        """
        :return:
        """
        sql = "select * from `superex_broker`.point_log"
        return sql

    @staticmethod
    @SqlTools.table_custom_condition
    def point_rank(*args, **kwargs):
        """
        :return:
        """
        sql = "select * from `superex_broker`.point_rank"
        return sql

    @staticmethod
    @SqlTools.table_custom_condition
    def point_rank_rewards(*args, **kwargs):
        """
        :return:
        """
        sql = "select * from `superex_broker`.point_rank_rewards"
        return sql

    @staticmethod
    @SqlTools.table_custom_condition
    def point_reward_pool(*args, **kwargs):
        """
        :return:
        """
        sql = "select * from `superex_broker`.point_reward_pool"
        return sql

    @staticmethod
    @SqlTools.table_custom_condition
    def point_reward_pool_log(*args, **kwargs):
        """
        :return:
        """
        sql = "select * from `superex_broker`.point_reward_pool_log"
        return sql

    @staticmethod
    @SqlTools.table_custom_condition
    def point_rule(*args, **kwargs):
        """
        :return:
        """
        sql = "select * from `superex_broker`.point_rule"
        return sql

    @staticmethod
    @SqlTools.table_custom_condition
    def point_sign(*args, **kwargs):
        """
        :return:
        """
        sql = "select * from `superex_broker`.point_sign"
        return sql

    @staticmethod
    @SqlTools.table_custom_condition
    def point_user_all(*args, **kwargs):
        """
        :return:
        """
        sql = "select * from `superex_broker`.point_user_all"
        return sql

    @staticmethod
    @SqlTools.table_custom_condition
    def point_user_info(*args, **kwargs):
        """
        :return:
        """
        sql = "select * from `superex_broker`.point_user_info"
        return sql

    @staticmethod
    @SqlTools.table_custom_condition
    def point_user_log(*args, **kwargs):
        """
        :return:
        """
        sql = "select * from `superex_broker`.point_user_log"
        return sql

    @staticmethod
    @SqlTools.table_custom_condition
    def point_winner(*args, **kwargs):
        """
        :return:
        """
        sql = "select * from `superex_broker`.point_winner"
        return sql

    @staticmethod
    @SqlTools.table_custom_condition
    def pos_time_limit(*args, **kwargs):
        """
        :return:
        """
        sql = "select * from `superex_broker`.pos_time_limit"
        return sql

    @staticmethod
    @SqlTools.table_custom_condition
    def rebate_reports(*args, **kwargs):
        """
        :return:
        """
        sql = "select * from `superex_broker`.rebate_reports"
        return sql

    @staticmethod
    @SqlTools.table_custom_condition
    def spot_record(*args, **kwargs):
        """
        :return:
        """
        sql = "select * from `superex_broker`.spot_record"
        return sql

    @staticmethod
    @SqlTools.table_custom_condition
    def spot_reports_broker_all(*args, **kwargs):
        """
        :return:
        """
        sql = "select * from `superex_broker`.spot_reports_broker_all"
        return sql

    @staticmethod
    @SqlTools.table_custom_condition
    def spot_reports_broker_day(*args, **kwargs):
        """
        :return:
        """
        sql = "select * from `superex_broker`.spot_reports_broker_day"
        return sql

    @staticmethod
    @SqlTools.table_custom_condition
    def spot_reports_detail(*args, **kwargs):
        """
        :return:
        """
        sql = "select * from `superex_broker`.spot_reports_detail"
        return sql

    @staticmethod
    @SqlTools.table_custom_condition
    def spot_reports_user_all(*args, **kwargs):
        """
        :return:
        """
        sql = "select * from `superex_broker`.spot_reports_user_all"
        return sql

    @staticmethod
    @SqlTools.table_custom_condition
    def spot_reports_user_day(*args, **kwargs):
        """
        :return:
        """
        sql = "select * from `superex_broker`.spot_reports_user_day"
        return sql

    @staticmethod
    @SqlTools.table_custom_condition
    def spread_type(*args, **kwargs):
        """
        :return:
        """
        sql = "select * from `superex_broker`.spread_type"
        return sql

    @staticmethod
    @SqlTools.table_custom_condition
    def spread_type_language(*args, **kwargs):
        """
        :return:
        """
        sql = "select * from `superex_broker`.spread_type_language"
        return sql

    @staticmethod
    @SqlTools.table_custom_condition
    def swap_record(*args, **kwargs):
        """
        :return:
        """
        sql = "select * from `superex_broker`.swap_record"
        return sql

    @staticmethod
    @SqlTools.table_custom_condition
    def swap_reports_broker_all(*args, **kwargs):
        """
        :return:
        """
        sql = "select * from `superex_broker`.swap_reports_broker_all"
        return sql

    @staticmethod
    @SqlTools.table_custom_condition
    def swap_reports_broker_day(*args, **kwargs):
        """
        :return:
        """
        sql = "select * from `superex_broker`.swap_reports_broker_day"
        return sql

    @staticmethod
    @SqlTools.table_custom_condition
    def swap_reports_detail(*args, **kwargs):
        """
        :return:
        """
        sql = "select * from `superex_broker`.swap_reports_detail"
        return sql

    @staticmethod
    @SqlTools.table_custom_condition
    def swap_reports_user_all(*args, **kwargs):
        """
        :return:
        """
        sql = "select * from `superex_broker`.swap_reports_user_all"
        return sql

    @staticmethod
    @SqlTools.table_custom_condition
    def swap_reports_user_day(*args, **kwargs):
        """
        :return:
        """
        sql = "select * from `superex_broker`.swap_reports_user_day"
        return sql

    @staticmethod
    @SqlTools.table_custom_condition
    def undo_log(*args, **kwargs):
        """
        :return:
        """
        sql = "select * from `superex_broker`.undo_log"
        return sql

    @staticmethod
    @SqlTools.table_custom_condition
    def user_assets(*args, **kwargs):
        """
        :return:
        """
        sql = "select * from `superex_broker`.user_assets"
        return sql

    @staticmethod
    @SqlTools.table_custom_condition
    def user_invitation(*args, **kwargs):
        """
        :return:
        """
        sql = "select * from `superex_broker`.user_invitation"
        return sql

    @staticmethod
    @SqlTools.table_custom_condition
    def user_invitation_config(*args, **kwargs):
        """
        :return:
        """
        sql = "select * from `superex_broker`.user_invitation_config"
        return sql

    @staticmethod
    @SqlTools.table_custom_condition
    def user_invitation_profit(*args, **kwargs):
        """
        :return:
        """
        sql = "select * from `superex_broker`.user_invitation_profit"
        return sql

    @staticmethod
    @SqlTools.table_custom_condition
    def user_invitation_record(*args, **kwargs):
        """
        :return:
        """
        sql = "select * from `superex_broker`.user_invitation_record"
        return sql

    @staticmethod
    @SqlTools.table_custom_condition
    def user_money_log(*args, **kwargs):
        """
        :return:
        """
        sql = "select * from `superex_broker`.user_money_log"
        return sql

    @staticmethod
    @SqlTools.table_custom_condition
    def user_reports_all(*args, **kwargs):
        """
        :return:
        """
        sql = "select * from `superex_broker`.user_reports_all"
        return sql

    @staticmethod
    @SqlTools.table_custom_condition
    def user_reports_day(*args, **kwargs):
        """
        :return:
        """
        sql = "select * from `superex_broker`.user_reports_day"
        return sql

    @staticmethod
    @SqlTools.table_custom_condition
    def vip_level(*args, **kwargs):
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


class SuperexBrokerCustom:
    """
    @ 自定义数据库查询方法
    @ 类方法由测试人员定义
    """

    @staticmethod
    @SqlTools.custom_sql
    def filter_broker_swap_record_group(start_time, end_time):
        sql = (f"select user_id,symbol,count(*) from `superex_broker`.swap_record "
               f"where order_create_time between '{start_time}' and '{end_time}'  "
               f"group by user_id,symbol ")
        return sql

    @staticmethod
    @SqlTools.custom_sql
    def filter_broker_normal_swap_record_group(start_time, end_time):
        sql = (f"select user_id,symbol,count(*) from `superex_broker`.normal_swap_record "
               f"where order_create_time between '{start_time}' and '{end_time}'  "
               f"group by user_id,symbol ")
        return sql


if __name__ == '__main__':
    test_base = SuperexBroker()
    test_custom = SuperexBrokerCustom()
=======
	"""
	@ 基础数据库查询方法
	@ 此类方法由脚本[generate_model_file.py]生成，不允许新增或者修改
	@ 此类方法由脚本[generate_model_file.py]生成，不允许新增或者修改
	@ 此类方法由脚本[generate_model_file.py]生成，不允许新增或者修改
	"""

	@staticmethod
	@SqlTools.table_custom_condition
	def broker(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_broker`.broker"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def broker_audit(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_broker`.broker_audit"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def broker_audit_history(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_broker`.broker_audit_history"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def broker_level_log(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_broker`.broker_level_log"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def broker_log(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_broker`.broker_log"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def broker_money_log(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_broker`.broker_money_log"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def channel(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_broker`.channel"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def correction(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_broker`.correction"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def correction_detail(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_broker`.correction_detail"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def correction_record(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_broker`.correction_record"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def normal_correction(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_broker`.normal_correction"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def normal_money_log(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_broker`.normal_money_log"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def normal_spot_record(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_broker`.normal_spot_record"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def normal_spot_reports_detail(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_broker`.normal_spot_reports_detail"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def normal_spot_reports_invitee_all(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_broker`.normal_spot_reports_invitee_all"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def normal_spot_reports_invitee_day(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_broker`.normal_spot_reports_invitee_day"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def normal_spot_reports_inviter_all(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_broker`.normal_spot_reports_inviter_all"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def normal_spot_reports_inviter_day(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_broker`.normal_spot_reports_inviter_day"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def normal_swap_record(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_broker`.normal_swap_record"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def normal_swap_reports_detail(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_broker`.normal_swap_reports_detail"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def normal_swap_reports_invitee_all(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_broker`.normal_swap_reports_invitee_all"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def normal_swap_reports_invitee_day(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_broker`.normal_swap_reports_invitee_day"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def normal_swap_reports_inviter_all(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_broker`.normal_swap_reports_inviter_all"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def normal_swap_reports_inviter_day(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_broker`.normal_swap_reports_inviter_day"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def normal_user_assets(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_broker`.normal_user_assets"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def point_config(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_broker`.point_config"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def point_deal_amount_all(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_broker`.point_deal_amount_all"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def point_draw(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_broker`.point_draw"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def point_invitation_config(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_broker`.point_invitation_config"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def point_level(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_broker`.point_level"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def point_log(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_broker`.point_log"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def point_rank(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_broker`.point_rank"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def point_rank_rewards(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_broker`.point_rank_rewards"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def point_reward_pool(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_broker`.point_reward_pool"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def point_reward_pool_log(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_broker`.point_reward_pool_log"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def point_rule(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_broker`.point_rule"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def point_sign(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_broker`.point_sign"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def point_user_all(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_broker`.point_user_all"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def point_user_info(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_broker`.point_user_info"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def point_user_log(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_broker`.point_user_log"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def point_winner(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_broker`.point_winner"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def pos_time_limit(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_broker`.pos_time_limit"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def rebate_reports(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_broker`.rebate_reports"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def spot_record(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_broker`.spot_record"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def spot_reports_broker_all(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_broker`.spot_reports_broker_all"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def spot_reports_broker_day(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_broker`.spot_reports_broker_day"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def spot_reports_detail(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_broker`.spot_reports_detail"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def spot_reports_user_all(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_broker`.spot_reports_user_all"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def spot_reports_user_day(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_broker`.spot_reports_user_day"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def spread_type(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_broker`.spread_type"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def spread_type_language(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_broker`.spread_type_language"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def swap_record(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_broker`.swap_record"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def swap_reports_broker_all(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_broker`.swap_reports_broker_all"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def swap_reports_broker_day(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_broker`.swap_reports_broker_day"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def swap_reports_detail(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_broker`.swap_reports_detail"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def swap_reports_user_all(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_broker`.swap_reports_user_all"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def swap_reports_user_day(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_broker`.swap_reports_user_day"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def undo_log(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_broker`.undo_log"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def user_assets(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_broker`.user_assets"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def user_invitation(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_broker`.user_invitation"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def user_invitation_config(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_broker`.user_invitation_config"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def user_invitation_profit(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_broker`.user_invitation_profit"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def user_invitation_record(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_broker`.user_invitation_record"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def user_money_log(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_broker`.user_money_log"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def user_reports_all(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_broker`.user_reports_all"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def user_reports_day(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_broker`.user_reports_day"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def vip_level(*args, **kwargs):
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
	test_base = SuperexBroker()
	test_custom = SuperexBrokerCustom()
>>>>>>> 227ea9f22f6121ab2171e0923716df6a7621e253
