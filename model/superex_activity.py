# !/usr/bin/env python
# -*- coding: utf-8 -*-
from utils.database.mysql_control import SqlTools


class SuperexActivityBase:
	"""
	@ 基础数据库查询方法
	@ 此类方法由脚本[generate_model_file.py]生成，不允许新增或者修改
	@ 此类方法由脚本[generate_model_file.py]生成，不允许新增或者修改
	@ 此类方法由脚本[generate_model_file.py]生成，不允许新增或者修改
	"""

	@staticmethod
	@SqlTools.table_custom_condition
	def query_ieo_config(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_activity`.ieo_config"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def query_ieo_content(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_activity`.ieo_content"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def query_ieo_currency_config(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_activity`.ieo_currency_config"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def query_ieo_distribution(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_activity`.ieo_distribution"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def query_ieo_operation_error_log(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_activity`.ieo_operation_error_log"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def query_ieo_order(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_activity`.ieo_order"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def query_ieo_rule(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_activity`.ieo_rule"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def query_ieo_stages(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_activity`.ieo_stages"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def query_ieo_vip_limit(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_activity`.ieo_vip_limit"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def query_mall_banner(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_activity`.mall_banner"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def query_mall_config(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_activity`.mall_config"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def query_mall_order_winner(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_activity`.mall_order_winner"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def query_mall_order_winner_imgs(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_activity`.mall_order_winner_imgs"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def query_mall_order_winner_memos(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_activity`.mall_order_winner_memos"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def query_mall_prize(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_activity`.mall_prize"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def query_mall_prize_lottery(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_activity`.mall_prize_lottery"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def query_mall_prize_memos(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_activity`.mall_prize_memos"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def query_mall_prize_order(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_activity`.mall_prize_order"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def query_mall_product(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_activity`.mall_product"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def query_mall_product_banner(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_activity`.mall_product_banner"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def query_mall_product_description_language(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_activity`.mall_product_description_language"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def query_mall_product_memos(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_activity`.mall_product_memos"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def query_mall_product_title_language(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_activity`.mall_product_title_language"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def query_mall_service_language(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_activity`.mall_service_language"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def query_operation_config(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_activity`.operation_config"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def query_operation_content(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_activity`.operation_content"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def query_operation_user_log(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_activity`.operation_user_log"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def query_task_award_log(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_activity`.task_award_log"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def query_task_data(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_activity`.task_data"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def query_task_et_rewards(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_activity`.task_et_rewards"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def query_task_et_rewards_config(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_activity`.task_et_rewards_config"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def query_task_language(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_activity`.task_language"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def query_task_push(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_activity`.task_push"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def query_task_reward(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_activity`.task_reward"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def query_task_rule(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_activity`.task_rule"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def query_task_template(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_activity`.task_template"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def query_task_title(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_activity`.task_title"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def query_task_user_progress(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_activity`.task_user_progress"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def query_task_version_config(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_activity`.task_version_config"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def query_task_version_info(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_activity`.task_version_info"
		return sql


class SuperexActivityCustom:
	"""
	@ 自定义数据库查询方法
	@ 类方法由测试人员定义
	"""

	@staticmethod
	@SqlTools.custom_sql
	def filter_tb_name():
		pass


if __name__ == '__main__':
	test_base = SuperexActivityBase()
	test_custom = SuperexActivityCustom()

