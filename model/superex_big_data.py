# !/usr/bin/env python
# -*- coding: utf-8 -*-
from utils.database.mysql_control import SqlTools


class SuperexBigData:
    """
    @ 基础数据库查询方法
    @ 此类方法由脚本[generate_model_file.py]生成，不允许新增或者修改
    @ 此类方法由脚本[generate_model_file.py]生成，不允许新增或者修改
    @ 此类方法由脚本[generate_model_file.py]生成，不允许新增或者修改
    """

    @staticmethod
    @SqlTools.table_custom_condition
    def api_key(*args, **kwargs):
        """
        :return:
        """
        sql = "select * from `superex_big_data`.api_key"
        return sql

    @staticmethod
    @SqlTools.table_custom_condition
    def country_code(*args, **kwargs):
        """
        :return:
        """
        sql = "select * from `superex_big_data`.country_code"
        return sql

    @staticmethod
    @SqlTools.table_custom_condition
    def currency_new_price(*args, **kwargs):
        """
        :return:
        """
        sql = "select * from `superex_big_data`.currency_new_price"
        return sql

    @staticmethod
    @SqlTools.table_custom_condition
    def day_behavior_statistics(*args, **kwargs):
        """
        :return:
        """
        sql = "select * from `superex_big_data`.day_behavior_statistics"
        return sql

    @staticmethod
    @SqlTools.table_custom_condition
    def day_deposit_statistics(*args, **kwargs):
        """
        :return:
        """
        sql = "select * from `superex_big_data`.day_deposit_statistics"
        return sql

    @staticmethod
    @SqlTools.table_custom_condition
    def day_first_behavior_statistics(*args, **kwargs):
        """
        :return:
        """
        sql = "select * from `superex_big_data`.day_first_behavior_statistics"
        return sql

    @staticmethod
    @SqlTools.table_custom_condition
    def day_trade_statistics(*args, **kwargs):
        """
        :return:
        """
        sql = "select * from `superex_big_data`.day_trade_statistics"
        return sql

    @staticmethod
    @SqlTools.table_custom_condition
    def deposit_sum(*args, **kwargs):
        """
        :return:
        """
        sql = "select * from `superex_big_data`.deposit_sum"
        return sql

    @staticmethod
    @SqlTools.table_custom_condition
    def k_line_day_price(*args, **kwargs):
        """
        :return:
        """
        sql = "select * from `superex_big_data`.k_line_day_price"
        return sql

    @staticmethod
    @SqlTools.table_custom_condition
    def otc_order(*args, **kwargs):
        """
        :return:
        """
        sql = "select * from `superex_big_data`.otc_order"
        return sql

    @staticmethod
    @SqlTools.table_custom_condition
    def platform_active_user(*args, **kwargs):
        """
        :return:
        """
        sql = "select * from `superex_big_data`.platform_active_user"
        return sql

    @staticmethod
    @SqlTools.table_custom_condition
    def platform_fee_sum(*args, **kwargs):
        """
        :return:
        """
        sql = "select * from `superex_big_data`.platform_fee_sum"
        return sql

    @staticmethod
    @SqlTools.table_custom_condition
    def platform_statistics(*args, **kwargs):
        """
        :return:
        """
        sql = "select * from `superex_big_data`.platform_statistics"
        return sql

    @staticmethod
    @SqlTools.table_custom_condition
    def platform_statistics_rebate_cashback(*args, **kwargs):
        """
        :return:
        """
        sql = "select * from `superex_big_data`.platform_statistics_rebate_cashback"
        return sql

    @staticmethod
    @SqlTools.table_custom_condition
    def platform_statistics_trade_spot(*args, **kwargs):
        """
        :return:
        """
        sql = "select * from `superex_big_data`.platform_statistics_trade_spot"
        return sql

    @staticmethod
    @SqlTools.table_custom_condition
    def platform_statistics_trade_spot_symbol(*args, **kwargs):
        """
        :return:
        """
        sql = "select * from `superex_big_data`.platform_statistics_trade_spot_symbol"
        return sql

    @staticmethod
    @SqlTools.table_custom_condition
    def platform_statistics_trade_swap(*args, **kwargs):
        """
        :return:
        """
        sql = "select * from `superex_big_data`.platform_statistics_trade_swap"
        return sql

    @staticmethod
    @SqlTools.table_custom_condition
    def platform_statistics_trade_swap_symbol(*args, **kwargs):
        """
        :return:
        """
        sql = "select * from `superex_big_data`.platform_statistics_trade_swap_symbol"
        return sql

    @staticmethod
    @SqlTools.table_custom_condition
    def platform_user_login_log(*args, **kwargs):
        """
        :return:
        """
        sql = "select * from `superex_big_data`.platform_user_login_log"
        return sql

    @staticmethod
    @SqlTools.table_custom_condition
    def single_currency_chain_min_price(*args, **kwargs):
        """
        :return:
        """
        sql = "select * from `superex_big_data`.single_currency_chain_min_price"
        return sql

    @staticmethod
    @SqlTools.table_custom_condition
    def single_currency_ieo(*args, **kwargs):
        """
        :return:
        """
        sql = "select * from `superex_big_data`.single_currency_ieo"
        return sql

    @staticmethod
    @SqlTools.table_custom_condition
    def single_currency_k_line(*args, **kwargs):
        """
        :return:
        """
        sql = "select * from `superex_big_data`.single_currency_k_line"
        return sql

    @staticmethod
    @SqlTools.table_custom_condition
    def snapshoot_platform_assets_statistics(*args, **kwargs):
        """
        :return:
        """
        sql = "select * from `superex_big_data`.snapshoot_platform_assets_statistics"
        return sql

    @staticmethod
    @SqlTools.table_custom_condition
    def snapshoot_user_assets_statistics(*args, **kwargs):
        """
        :return:
        """
        sql = "select * from `superex_big_data`.snapshoot_user_assets_statistics"
        return sql

    @staticmethod
    @SqlTools.table_custom_condition
    def spot_marketer_statistics(*args, **kwargs):
        """
        :return:
        """
        sql = "select * from `superex_big_data`.spot_marketer_statistics"
        return sql

    @staticmethod
    @SqlTools.table_custom_condition
    def spot_order(*args, **kwargs):
        """
        :return:
        """
        sql = "select * from `superex_big_data`.spot_order"
        return sql

    @staticmethod
    @SqlTools.table_custom_condition
    def spot_order_record(*args, **kwargs):
        """
        :return:
        """
        sql = "select * from `superex_big_data`.spot_order_record"
        return sql

    @staticmethod
    @SqlTools.table_custom_condition
    def spot_user_assets_statistics(*args, **kwargs):
        """
        :return:
        """
        sql = "select * from `superex_big_data`.spot_user_assets_statistics"
        return sql

    @staticmethod
    @SqlTools.table_custom_condition
    def swap_front_finance_record(*args, **kwargs):
        """
        :return:
        """
        sql = "select * from `superex_big_data`.swap_front_finance_record"
        return sql

    @staticmethod
    @SqlTools.table_custom_condition
    def swap_front_order(*args, **kwargs):
        """
        :return:
        """
        sql = "select * from `superex_big_data`.swap_front_order"
        return sql

    @staticmethod
    @SqlTools.table_custom_condition
    def swap_front_order_record(*args, **kwargs):
        """
        :return:
        """
        sql = "select * from `superex_big_data`.swap_front_order_record"
        return sql

    @staticmethod
    @SqlTools.table_custom_condition
    def user_currency_avg(*args, **kwargs):
        """
        :return:
        """
        sql = "select * from `superex_big_data`.user_currency_avg"
        return sql

    @staticmethod
    @SqlTools.table_custom_condition
    def user_currency_order(*args, **kwargs):
        """
        :return:
        """
        sql = "select * from `superex_big_data`.user_currency_order"
        return sql

    @staticmethod
    @SqlTools.table_custom_condition
    def user_first_deposit_time(*args, **kwargs):
        """
        :return:
        """
        sql = "select * from `superex_big_data`.user_first_deposit_time"
        return sql

    @staticmethod
    @SqlTools.table_custom_condition
    def user_hotspot(*args, **kwargs):
        """
        :return:
        """
        sql = "select * from `superex_big_data`.user_hotspot"
        return sql

    @staticmethod
    @SqlTools.table_custom_condition
    def user_tag(*args, **kwargs):
        """
        :return:
        """
        sql = "select * from `superex_big_data`.user_tag"
        return sql


class SuperexBigDataCustom:
    """
    @ 自定义数据库查询方法
    @ 类方法由测试人员定义
    """

    @staticmethod
    @SqlTools.custom_sql
    def filter_tb_name():
        pass


if __name__ == '__main__':
    test_base = SuperexBigData()
    test_custom = SuperexBigDataCustom()
