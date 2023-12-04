# !/usr/bin/env python
# -*- coding: utf-8 -*-
from utils.database.mysql_control import SqlTools


class SuperexTrade:
    """
    @ 基础数据库查询方法
    @ 此类方法由脚本[generate_model_file.py]生成，不允许新增或者修改
    @ 此类方法由脚本[generate_model_file.py]生成，不允许新增或者修改
    @ 此类方法由脚本[generate_model_file.py]生成，不允许新增或者修改
    """

    @staticmethod
    @SqlTools.table_custom_condition
    def accounting_admin_address(*args, **kwargs):
        """
        :return:
        """
        sql = "select * from `superex_trade`.accounting_admin_address"
        return sql

    @staticmethod
    @SqlTools.table_custom_condition
    def accounting_currency_chain(*args, **kwargs):
        """
        :return:
        """
        sql = "select * from `superex_trade`.accounting_currency_chain"
        return sql

    @staticmethod
    @SqlTools.table_custom_condition
    def accounting_currency_chain_config(*args, **kwargs):
        """
        :return:
        """
        sql = "select * from `superex_trade`.accounting_currency_chain_config"
        return sql

    @staticmethod
    @SqlTools.table_custom_condition
    def accounting_user_charge_address(*args, **kwargs):
        """
        :return:
        """
        sql = "select * from `superex_trade`.accounting_user_charge_address"
        return sql

    @staticmethod
    @SqlTools.table_custom_condition
    def accounting_user_currency_order(*args, **kwargs):
        """
        :return:
        """
        sql = "select * from `superex_trade`.accounting_user_currency_order"
        return sql

    @staticmethod
    @SqlTools.table_custom_condition
    def admin_address(*args, **kwargs):
        """
        :return:
        """
        sql = "select * from `superex_trade`.admin_address"
        return sql

    @staticmethod
    @SqlTools.table_custom_condition
    def admin_address_copy1(*args, **kwargs):
        """
        :return:
        """
        sql = "select * from `superex_trade`.admin_address_copy1"
        return sql

    @staticmethod
    @SqlTools.table_custom_condition
    def admin_currency_order(*args, **kwargs):
        """
        :return:
        """
        sql = "select * from `superex_trade`.admin_currency_order"
        return sql

    @staticmethod
    @SqlTools.table_custom_condition
    def admin_notice(*args, **kwargs):
        """
        :return:
        """
        sql = "select * from `superex_trade`.admin_notice"
        return sql

    @staticmethod
    @SqlTools.table_custom_condition
    def admin_wallet_record(*args, **kwargs):
        """
        :return:
        """
        sql = "select * from `superex_trade`.admin_wallet_record"
        return sql

    @staticmethod
    @SqlTools.table_custom_condition
    def area(*args, **kwargs):
        """
        :return:
        """
        sql = "select * from `superex_trade`.area"
        return sql

    @staticmethod
    @SqlTools.table_custom_condition
    def area_currency(*args, **kwargs):
        """
        :return:
        """
        sql = "select * from `superex_trade`.area_currency"
        return sql

    @staticmethod
    @SqlTools.table_custom_condition
    def bak_otc_currency_config(*args, **kwargs):
        """
        :return:
        """
        sql = "select * from `superex_trade`.bak_otc_currency_config"
        return sql

    @staticmethod
    @SqlTools.table_custom_condition
    def bak_otc_fiat_config(*args, **kwargs):
        """
        :return:
        """
        sql = "select * from `superex_trade`.bak_otc_fiat_config"
        return sql

    @staticmethod
    @SqlTools.table_custom_condition
    def bigdata_spot_early_warning(*args, **kwargs):
        """
        :return:
        """
        sql = "select * from `superex_trade`.bigdata_spot_early_warning"
        return sql

    @staticmethod
    @SqlTools.table_custom_condition
    def bigdata_spot_risk_control(*args, **kwargs):
        """
        :return:
        """
        sql = "select * from `superex_trade`.bigdata_spot_risk_control"
        return sql

    @staticmethod
    @SqlTools.table_custom_condition
    def chat_message(*args, **kwargs):
        """
        :return:
        """
        sql = "select * from `superex_trade`.chat_message"
        return sql

    @staticmethod
    @SqlTools.table_custom_condition
    def chat_user_record(*args, **kwargs):
        """
        :return:
        """
        sql = "select * from `superex_trade`.chat_user_record"
        return sql

    @staticmethod
    @SqlTools.table_custom_condition
    def currency(*args, **kwargs):
        """
        :return:
        """
        sql = "select * from `superex_trade`.currency"
        return sql

    @staticmethod
    @SqlTools.table_custom_condition
    def currency_address_info(*args, **kwargs):
        """
        :return:
        """
        sql = "select * from `superex_trade`.currency_address_info"
        return sql

    @staticmethod
    @SqlTools.table_custom_condition
    def currency_chain(*args, **kwargs):
        """
        :return:
        """
        sql = "select * from `superex_trade`.currency_chain"
        return sql

    @staticmethod
    @SqlTools.table_custom_condition
    def currency_chain_config(*args, **kwargs):
        """
        :return:
        """
        sql = "select * from `superex_trade`.currency_chain_config"
        return sql

    @staticmethod
    @SqlTools.table_custom_condition
    def currency_chain_log(*args, **kwargs):
        """
        :return:
        """
        sql = "select * from `superex_trade`.currency_chain_log"
        return sql

    @staticmethod
    @SqlTools.table_custom_condition
    def currency_chain_log_detail(*args, **kwargs):
        """
        :return:
        """
        sql = "select * from `superex_trade`.currency_chain_log_detail"
        return sql

    @staticmethod
    @SqlTools.table_custom_condition
    def currency_gas_config(*args, **kwargs):
        """
        :return:
        """
        sql = "select * from `superex_trade`.currency_gas_config"
        return sql

    @staticmethod
    @SqlTools.table_custom_condition
    def currency_label(*args, **kwargs):
        """
        :return:
        """
        sql = "select * from `superex_trade`.currency_label"
        return sql

    @staticmethod
    @SqlTools.table_custom_condition
    def finance_assets_detail(*args, **kwargs):
        """
        :return:
        """
        sql = "select * from `superex_trade`.finance_assets_detail"
        return sql

    @staticmethod
    @SqlTools.table_custom_condition
    def finance_assets_detail_bak(*args, **kwargs):
        """
        :return:
        """
        sql = "select * from `superex_trade`.finance_assets_detail_bak"
        return sql

    @staticmethod
    @SqlTools.table_custom_condition
    def finance_platform(*args, **kwargs):
        """
        :return:
        """
        sql = "select * from `superex_trade`.finance_platform"
        return sql

    @staticmethod
    @SqlTools.table_custom_condition
    def finance_wallet_config(*args, **kwargs):
        """
        :return:
        """
        sql = "select * from `superex_trade`.finance_wallet_config"
        return sql

    @staticmethod
    @SqlTools.table_custom_condition
    def hot_config(*args, **kwargs):
        """
        :return:
        """
        sql = "select * from `superex_trade`.hot_config"
        return sql

    @staticmethod
    @SqlTools.table_custom_condition
    def internal_transfer_config(*args, **kwargs):
        """
        :return:
        """
        sql = "select * from `superex_trade`.internal_transfer_config"
        return sql

    @staticmethod
    @SqlTools.table_custom_condition
    def internal_transfer_order(*args, **kwargs):
        """
        :return:
        """
        sql = "select * from `superex_trade`.internal_transfer_order"
        return sql

    @staticmethod
    @SqlTools.table_custom_condition
    def international(*args, **kwargs):
        """
        :return:
        """
        sql = "select * from `superex_trade`.international"
        return sql

    @staticmethod
    @SqlTools.table_custom_condition
    def international_template(*args, **kwargs):
        """
        :return:
        """
        sql = "select * from `superex_trade`.international_template"
        return sql

    @staticmethod
    @SqlTools.table_custom_condition
    def language(*args, **kwargs):
        """
        :return:
        """
        sql = "select * from `superex_trade`.language"
        return sql

    @staticmethod
    @SqlTools.table_custom_condition
    def operation_summary(*args, **kwargs):
        """
        :return:
        """
        sql = "select * from `superex_trade`.operation_summary"
        return sql

    @staticmethod
    @SqlTools.table_custom_condition
    def otc_ad(*args, **kwargs):
        """
        :return:
        """
        sql = "select * from `superex_trade`.otc_ad"
        return sql

    @staticmethod
    @SqlTools.table_custom_condition
    def otc_ad_payment(*args, **kwargs):
        """
        :return:
        """
        sql = "select * from `superex_trade`.otc_ad_payment"
        return sql

    @staticmethod
    @SqlTools.table_custom_condition
    def otc_ad_record(*args, **kwargs):
        """
        :return:
        """
        sql = "select * from `superex_trade`.otc_ad_record"
        return sql

    @staticmethod
    @SqlTools.table_custom_condition
    def otc_appeal(*args, **kwargs):
        """
        :return:
        """
        sql = "select * from `superex_trade`.otc_appeal"
        return sql

    @staticmethod
    @SqlTools.table_custom_condition
    def otc_config(*args, **kwargs):
        """
        :return:
        """
        sql = "select * from `superex_trade`.otc_config"
        return sql

    @staticmethod
    @SqlTools.table_custom_condition
    def otc_currency_config(*args, **kwargs):
        """
        :return:
        """
        sql = "select * from `superex_trade`.otc_currency_config"
        return sql

    @staticmethod
    @SqlTools.table_custom_condition
    def otc_favorability(*args, **kwargs):
        """
        :return:
        """
        sql = "select * from `superex_trade`.otc_favorability"
        return sql

    @staticmethod
    @SqlTools.table_custom_condition
    def otc_fiat_config(*args, **kwargs):
        """
        :return:
        """
        sql = "select * from `superex_trade`.otc_fiat_config"
        return sql

    @staticmethod
    @SqlTools.table_custom_condition
    def otc_finance_record(*args, **kwargs):
        """
        :return:
        """
        sql = "select * from `superex_trade`.otc_finance_record"
        return sql

    @staticmethod
    @SqlTools.table_custom_condition
    def otc_order(*args, **kwargs):
        """
        :return:
        """
        sql = "select * from `superex_trade`.otc_order"
        return sql

    @staticmethod
    @SqlTools.table_custom_condition
    def otc_order_detail(*args, **kwargs):
        """
        :return:
        """
        sql = "select * from `superex_trade`.otc_order_detail"
        return sql

    @staticmethod
    @SqlTools.table_custom_condition
    def otc_order_payment(*args, **kwargs):
        """
        :return:
        """
        sql = "select * from `superex_trade`.otc_order_payment"
        return sql

    @staticmethod
    @SqlTools.table_custom_condition
    def otc_user_assets(*args, **kwargs):
        """
        :return:
        """
        sql = "select * from `superex_trade`.otc_user_assets"
        return sql

    @staticmethod
    @SqlTools.table_custom_condition
    def otc_user_data(*args, **kwargs):
        """
        :return:
        """
        sql = "select * from `superex_trade`.otc_user_data"
        return sql

    @staticmethod
    @SqlTools.table_custom_condition
    def otc_user_payment(*args, **kwargs):
        """
        :return:
        """
        sql = "select * from `superex_trade`.otc_user_payment"
        return sql

    @staticmethod
    @SqlTools.table_custom_condition
    def otc_user_restrain(*args, **kwargs):
        """
        :return:
        """
        sql = "select * from `superex_trade`.otc_user_restrain"
        return sql

    @staticmethod
    @SqlTools.table_custom_condition
    def payment(*args, **kwargs):
        """
        :return:
        """
        sql = "select * from `superex_trade`.payment"
        return sql

    @staticmethod
    @SqlTools.table_custom_condition
    def payment_fiat(*args, **kwargs):
        """
        :return:
        """
        sql = "select * from `superex_trade`.payment_fiat"
        return sql

    @staticmethod
    @SqlTools.table_custom_condition
    def payment_field(*args, **kwargs):
        """
        :return:
        """
        sql = "select * from `superex_trade`.payment_field"
        return sql

    @staticmethod
    @SqlTools.table_custom_condition
    def payment_intl(*args, **kwargs):
        """
        :return:
        """
        sql = "select * from `superex_trade`.payment_intl"
        return sql

    @staticmethod
    @SqlTools.table_custom_condition
    def phone_model(*args, **kwargs):
        """
        :return:
        """
        sql = "select * from `superex_trade`.phone_model"
        return sql

    @staticmethod
    @SqlTools.table_custom_condition
    def plate(*args, **kwargs):
        """
        :return:
        """
        sql = "select * from `superex_trade`.plate"
        return sql

    @staticmethod
    @SqlTools.table_custom_condition
    def plate_currency(*args, **kwargs):
        """
        :return:
        """
        sql = "select * from `superex_trade`.plate_currency"
        return sql

    @staticmethod
    @SqlTools.table_custom_condition
    def plate_language(*args, **kwargs):
        """
        :return:
        """
        sql = "select * from `superex_trade`.plate_language"
        return sql

    @staticmethod
    @SqlTools.table_custom_condition
    def reward(*args, **kwargs):
        """
        :return:
        """
        sql = "select * from `superex_trade`.reward"
        return sql

    @staticmethod
    @SqlTools.table_custom_condition
    def sms_template(*args, **kwargs):
        """
        :return:
        """
        sql = "select * from `superex_trade`.sms_template"
        return sql

    @staticmethod
    @SqlTools.table_custom_condition
    def spot_api_key(*args, **kwargs):
        """
        :return:
        """
        sql = "select * from `superex_trade`.spot_api_key"
        return sql

    @staticmethod
    @SqlTools.table_custom_condition
    def spot_area(*args, **kwargs):
        """
        :return:
        """
        sql = "select * from `superex_trade`.spot_area"
        return sql

    @staticmethod
    @SqlTools.table_custom_condition
    def spot_asset_change(*args, **kwargs):
        """
        :return:
        """
        sql = "select * from `superex_trade`.spot_asset_change"
        return sql

    @staticmethod
    @SqlTools.table_custom_condition
    def spot_config(*args, **kwargs):
        """
        :return:
        """
        sql = "select * from `superex_trade`.spot_config"
        return sql

    @staticmethod
    @SqlTools.table_custom_condition
    def spot_config_price(*args, **kwargs):
        """
        :return:
        """
        sql = "select * from `superex_trade`.spot_config_price"
        return sql

    @staticmethod
    @SqlTools.table_custom_condition
    def spot_config_whitelist(*args, **kwargs):
        """
        :return:
        """
        sql = "select * from `superex_trade`.spot_config_whitelist"
        return sql

    @staticmethod
    @SqlTools.table_custom_condition
    def spot_daily_volume(*args, **kwargs):
        """
        :return:
        """
        sql = "select * from `superex_trade`.spot_daily_volume"
        return sql

    @staticmethod
    @SqlTools.table_custom_condition
    def spot_finance_record(*args, **kwargs):
        """
        :return:
        """
        sql = "select * from `superex_trade`.spot_finance_record"
        return sql

    @staticmethod
    @SqlTools.table_custom_condition
    def spot_hedge(*args, **kwargs):
        """
        :return:
        """
        sql = "select * from `superex_trade`.spot_hedge"
        return sql

    @staticmethod
    @SqlTools.table_custom_condition
    def spot_hedge_log(*args, **kwargs):
        """
        :return:
        """
        sql = "select * from `superex_trade`.spot_hedge_log"
        return sql

    @staticmethod
    @SqlTools.table_custom_condition
    def spot_hedge_robot_log(*args, **kwargs):
        """
        :return:
        """
        sql = "select * from `superex_trade`.spot_hedge_robot_log"
        return sql

    @staticmethod
    @SqlTools.table_custom_condition
    def spot_hedge_trade_log(*args, **kwargs):
        """
        :return:
        """
        sql = "select * from `superex_trade`.spot_hedge_trade_log"
        return sql

    @staticmethod
    @SqlTools.table_custom_condition
    def spot_hedge_trade_log_dex(*args, **kwargs):
        """
        :return:
        """
        sql = "select * from `superex_trade`.spot_hedge_trade_log_dex"
        return sql

    @staticmethod
    @SqlTools.table_custom_condition
    def spot_index(*args, **kwargs):
        """
        :return:
        """
        sql = "select * from `superex_trade`.spot_index"
        return sql

    @staticmethod
    @SqlTools.table_custom_condition
    def spot_maker(*args, **kwargs):
        """
        :return:
        """
        sql = "select * from `superex_trade`.spot_maker"
        return sql

    @staticmethod
    @SqlTools.table_custom_condition
    def spot_market(*args, **kwargs):
        """
        :return:
        """
        sql = "select * from `superex_trade`.spot_market"
        return sql

    @staticmethod
    @SqlTools.table_custom_condition
    def spot_market_platform(*args, **kwargs):
        """
        :return:
        """
        sql = "select * from `superex_trade`.spot_market_platform"
        return sql

    @staticmethod
    @SqlTools.table_custom_condition
    def spot_order(*args, **kwargs):
        """
        :return:
        """
        sql = "select * from `superex_trade`.spot_order"
        return sql

    @staticmethod
    @SqlTools.table_custom_condition
    def spot_order_record(*args, **kwargs):
        """
        :return:
        """
        sql = "select * from `superex_trade`.spot_order_record"
        return sql

    @staticmethod
    @SqlTools.table_custom_condition
    def spot_platform(*args, **kwargs):
        """
        :return:
        """
        sql = "select * from `superex_trade`.spot_platform"
        return sql

    @staticmethod
    @SqlTools.table_custom_condition
    def spot_self(*args, **kwargs):
        """
        :return:
        """
        sql = "select * from `superex_trade`.spot_self"
        return sql

    @staticmethod
    @SqlTools.table_custom_condition
    def spot_statement(*args, **kwargs):
        """
        :return:
        """
        sql = "select * from `superex_trade`.spot_statement"
        return sql

    @staticmethod
    @SqlTools.table_custom_condition
    def spot_user_assets(*args, **kwargs):
        """
        :return:
        """
        sql = "select * from `superex_trade`.spot_user_assets"
        return sql

    @staticmethod
    @SqlTools.table_custom_condition
    def super_add_deposit_record(*args, **kwargs):
        """
        :return:
        """
        sql = "select * from `superex_trade`.super_add_deposit_record"
        return sql

    @staticmethod
    @SqlTools.table_custom_condition
    def super_contract_config(*args, **kwargs):
        """
        :return:
        """
        sql = "select * from `superex_trade`.super_contract_config"
        return sql

    @staticmethod
    @SqlTools.table_custom_condition
    def super_currency(*args, **kwargs):
        """
        :return:
        """
        sql = "select * from `superex_trade`.super_currency"
        return sql

    @staticmethod
    @SqlTools.table_custom_condition
    def super_currency_config(*args, **kwargs):
        """
        :return:
        """
        sql = "select * from `superex_trade`.super_currency_config"
        return sql

    @staticmethod
    @SqlTools.table_custom_condition
    def super_experience_gold(*args, **kwargs):
        """
        :return:
        """
        sql = "select * from `superex_trade`.super_experience_gold"
        return sql

    @staticmethod
    @SqlTools.table_custom_condition
    def super_finance_record(*args, **kwargs):
        """
        :return:
        """
        sql = "select * from `superex_trade`.super_finance_record"
        return sql

    @staticmethod
    @SqlTools.table_custom_condition
    def super_free_gold(*args, **kwargs):
        """
        :return:
        """
        sql = "select * from `superex_trade`.super_free_gold"
        return sql

    @staticmethod
    @SqlTools.table_custom_condition
    def super_give_config(*args, **kwargs):
        """
        :return:
        """
        sql = "select * from `superex_trade`.super_give_config"
        return sql

    @staticmethod
    @SqlTools.table_custom_condition
    def super_give_grant_record(*args, **kwargs):
        """
        :return:
        """
        sql = "select * from `superex_trade`.super_give_grant_record"
        return sql

    @staticmethod
    @SqlTools.table_custom_condition
    def super_order_record(*args, **kwargs):
        """
        :return:
        """
        sql = "select * from `superex_trade`.super_order_record"
        return sql

    @staticmethod
    @SqlTools.table_custom_condition
    def super_position(*args, **kwargs):
        """
        :return:
        """
        sql = "select * from `superex_trade`.super_position"
        return sql

    @staticmethod
    @SqlTools.table_custom_condition
    def super_user_assets(*args, **kwargs):
        """
        :return:
        """
        sql = "select * from `superex_trade`.super_user_assets"
        return sql

    @staticmethod
    @SqlTools.table_custom_condition
    def swap_adjust_factor(*args, **kwargs):
        """
        :return:
        """
        sql = "select * from `superex_trade`.swap_adjust_factor"
        return sql

    @staticmethod
    @SqlTools.table_custom_condition
    def swap_daily_volume(*args, **kwargs):
        """
        :return:
        """
        sql = "select * from `superex_trade`.swap_daily_volume"
        return sql

    @staticmethod
    @SqlTools.table_custom_condition
    def swap_experience_gold(*args, **kwargs):
        """
        :return:
        """
        sql = "select * from `superex_trade`.swap_experience_gold"
        return sql

    @staticmethod
    @SqlTools.table_custom_condition
    def swap_front_config(*args, **kwargs):
        """
        :return:
        """
        sql = "select * from `superex_trade`.swap_front_config"
        return sql

    @staticmethod
    @SqlTools.table_custom_condition
    def swap_front_finance_record(*args, **kwargs):
        """
        :return:
        """
        sql = "select * from `superex_trade`.swap_front_finance_record"
        return sql

    @staticmethod
    @SqlTools.table_custom_condition
    def swap_front_funds_rate(*args, **kwargs):
        """
        :return:
        """
        sql = "select * from `superex_trade`.swap_front_funds_rate"
        return sql

    @staticmethod
    @SqlTools.table_custom_condition
    def swap_front_liquidation(*args, **kwargs):
        """
        :return:
        """
        sql = "select * from `superex_trade`.swap_front_liquidation"
        return sql

    @staticmethod
    @SqlTools.table_custom_condition
    def swap_front_order(*args, **kwargs):
        """
        :return:
        """
        sql = "select * from `superex_trade`.swap_front_order"
        return sql

    @staticmethod
    @SqlTools.table_custom_condition
    def swap_front_order_plan(*args, **kwargs):
        """
        :return:
        """
        sql = "select * from `superex_trade`.swap_front_order_plan"
        return sql

    @staticmethod
    @SqlTools.table_custom_condition
    def swap_front_order_record(*args, **kwargs):
        """
        :return:
        """
        sql = "select * from `superex_trade`.swap_front_order_record"
        return sql

    @staticmethod
    @SqlTools.table_custom_condition
    def swap_front_position(*args, **kwargs):
        """
        :return:
        """
        sql = "select * from `superex_trade`.swap_front_position"
        return sql

    @staticmethod
    @SqlTools.table_custom_condition
    def swap_front_user_assets(*args, **kwargs):
        """
        :return:
        """
        sql = "select * from `superex_trade`.swap_front_user_assets"
        return sql

    @staticmethod
    @SqlTools.table_custom_condition
    def swap_front_user_config(*args, **kwargs):
        """
        :return:
        """
        sql = "select * from `superex_trade`.swap_front_user_config"
        return sql

    @staticmethod
    @SqlTools.table_custom_condition
    def swap_front_user_leverage(*args, **kwargs):
        """
        :return:
        """
        sql = "select * from `superex_trade`.swap_front_user_leverage"
        return sql

    @staticmethod
    @SqlTools.table_custom_condition
    def swap_maker(*args, **kwargs):
        """
        :return:
        """
        sql = "select * from `superex_trade`.swap_maker"
        return sql

    @staticmethod
    @SqlTools.table_custom_condition
    def swap_market(*args, **kwargs):
        """
        :return:
        """
        sql = "select * from `superex_trade`.swap_market"
        return sql

    @staticmethod
    @SqlTools.table_custom_condition
    def swap_market_platform(*args, **kwargs):
        """
        :return:
        """
        sql = "select * from `superex_trade`.swap_market_platform"
        return sql

    @staticmethod
    @SqlTools.table_custom_condition
    def swap_position_factor(*args, **kwargs):
        """
        :return:
        """
        sql = "select * from `superex_trade`.swap_position_factor"
        return sql

    @staticmethod
    @SqlTools.table_custom_condition
    def swap_reverse_config(*args, **kwargs):
        """
        :return:
        """
        sql = "select * from `superex_trade`.swap_reverse_config"
        return sql

    @staticmethod
    @SqlTools.table_custom_condition
    def swap_reverse_finance_record(*args, **kwargs):
        """
        :return:
        """
        sql = "select * from `superex_trade`.swap_reverse_finance_record"
        return sql

    @staticmethod
    @SqlTools.table_custom_condition
    def swap_reverse_funds_rate(*args, **kwargs):
        """
        :return:
        """
        sql = "select * from `superex_trade`.swap_reverse_funds_rate"
        return sql

    @staticmethod
    @SqlTools.table_custom_condition
    def swap_reverse_liquidation(*args, **kwargs):
        """
        :return:
        """
        sql = "select * from `superex_trade`.swap_reverse_liquidation"
        return sql

    @staticmethod
    @SqlTools.table_custom_condition
    def swap_reverse_order(*args, **kwargs):
        """
        :return:
        """
        sql = "select * from `superex_trade`.swap_reverse_order"
        return sql

    @staticmethod
    @SqlTools.table_custom_condition
    def swap_reverse_order_plan(*args, **kwargs):
        """
        :return:
        """
        sql = "select * from `superex_trade`.swap_reverse_order_plan"
        return sql

    @staticmethod
    @SqlTools.table_custom_condition
    def swap_reverse_order_record(*args, **kwargs):
        """
        :return:
        """
        sql = "select * from `superex_trade`.swap_reverse_order_record"
        return sql

    @staticmethod
    @SqlTools.table_custom_condition
    def swap_reverse_position(*args, **kwargs):
        """
        :return:
        """
        sql = "select * from `superex_trade`.swap_reverse_position"
        return sql

    @staticmethod
    @SqlTools.table_custom_condition
    def swap_reverse_user_assets(*args, **kwargs):
        """
        :return:
        """
        sql = "select * from `superex_trade`.swap_reverse_user_assets"
        return sql

    @staticmethod
    @SqlTools.table_custom_condition
    def swap_reverse_user_leverage(*args, **kwargs):
        """
        :return:
        """
        sql = "select * from `superex_trade`.swap_reverse_user_leverage"
        return sql

    @staticmethod
    @SqlTools.table_custom_condition
    def swap_stop_profit_loss(*args, **kwargs):
        """
        :return:
        """
        sql = "select * from `superex_trade`.swap_stop_profit_loss"
        return sql

    @staticmethod
    @SqlTools.table_custom_condition
    def system_dex_market(*args, **kwargs):
        """
        :return:
        """
        sql = "select * from `superex_trade`.system_dex_market"
        return sql

    @staticmethod
    @SqlTools.table_custom_condition
    def system_self_market(*args, **kwargs):
        """
        :return:
        """
        sql = "select * from `superex_trade`.system_self_market"
        return sql

    @staticmethod
    @SqlTools.table_custom_condition
    def system_self_market_price_log(*args, **kwargs):
        """
        :return:
        """
        sql = "select * from `superex_trade`.system_self_market_price_log"
        return sql

    @staticmethod
    @SqlTools.table_custom_condition
    def transfer_order(*args, **kwargs):
        """
        :return:
        """
        sql = "select * from `superex_trade`.transfer_order"
        return sql

    @staticmethod
    @SqlTools.table_custom_condition
    def undo_log(*args, **kwargs):
        """
        :return:
        """
        sql = "select * from `superex_trade`.undo_log"
        return sql

    @staticmethod
    @SqlTools.table_custom_condition
    def user_charge_address(*args, **kwargs):
        """
        :return:
        """
        sql = "select * from `superex_trade`.user_charge_address"
        return sql

    @staticmethod
    @SqlTools.table_custom_condition
    def user_charge_address_bak(*args, **kwargs):
        """
        :return:
        """
        sql = "select * from `superex_trade`.user_charge_address_bak"
        return sql

    @staticmethod
    @SqlTools.table_custom_condition
    def user_charge_address_copy1(*args, **kwargs):
        """
        :return:
        """
        sql = "select * from `superex_trade`.user_charge_address_copy1"
        return sql

    @staticmethod
    @SqlTools.table_custom_condition
    def user_currency_order(*args, **kwargs):
        """
        :return:
        """
        sql = "select * from `superex_trade`.user_currency_order"
        return sql

    @staticmethod
    @SqlTools.table_custom_condition
    def user_invitation(*args, **kwargs):
        """
        :return:
        """
        sql = "select * from `superex_trade`.user_invitation"
        return sql

    @staticmethod
    @SqlTools.table_custom_condition
    def user_invitation_config(*args, **kwargs):
        """
        :return:
        """
        sql = "select * from `superex_trade`.user_invitation_config"
        return sql

    @staticmethod
    @SqlTools.table_custom_condition
    def user_invitation_profit(*args, **kwargs):
        """
        :return:
        """
        sql = "select * from `superex_trade`.user_invitation_profit"
        return sql

    @staticmethod
    @SqlTools.table_custom_condition
    def user_invitation_profit_2022_04_13(*args, **kwargs):
        """
        :return:
        """
        sql = "select * from `superex_trade`.user_invitation_profit_2022_04_13"
        return sql

    @staticmethod
    @SqlTools.table_custom_condition
    def user_invitation_profit_2022_04_13_copy1(*args, **kwargs):
        """
        :return:
        """
        sql = "select * from `superex_trade`.user_invitation_profit_2022_04_13_copy1"
        return sql

    @staticmethod
    @SqlTools.table_custom_condition
    def user_invitation_profit_2022_04_14(*args, **kwargs):
        """
        :return:
        """
        sql = "select * from `superex_trade`.user_invitation_profit_2022_04_14"
        return sql

    @staticmethod
    @SqlTools.table_custom_condition
    def user_invitation_profit_2022_04_15(*args, **kwargs):
        """
        :return:
        """
        sql = "select * from `superex_trade`.user_invitation_profit_2022_04_15"
        return sql

    @staticmethod
    @SqlTools.table_custom_condition
    def user_invitation_profit_2022_04_16(*args, **kwargs):
        """
        :return:
        """
        sql = "select * from `superex_trade`.user_invitation_profit_2022_04_16"
        return sql

    @staticmethod
    @SqlTools.table_custom_condition
    def user_invitation_profit_2022_04_17(*args, **kwargs):
        """
        :return:
        """
        sql = "select * from `superex_trade`.user_invitation_profit_2022_04_17"
        return sql

    @staticmethod
    @SqlTools.table_custom_condition
    def user_invitation_profit_2022_04_18(*args, **kwargs):
        """
        :return:
        """
        sql = "select * from `superex_trade`.user_invitation_profit_2022_04_18"
        return sql

    @staticmethod
    @SqlTools.table_custom_condition
    def user_invitation_profit_2022_04_19(*args, **kwargs):
        """
        :return:
        """
        sql = "select * from `superex_trade`.user_invitation_profit_2022_04_19"
        return sql

    @staticmethod
    @SqlTools.table_custom_condition
    def user_invitation_profit_2022_04_20(*args, **kwargs):
        """
        :return:
        """
        sql = "select * from `superex_trade`.user_invitation_profit_2022_04_20"
        return sql

    @staticmethod
    @SqlTools.table_custom_condition
    def user_invitation_profit_2022_04_21(*args, **kwargs):
        """
        :return:
        """
        sql = "select * from `superex_trade`.user_invitation_profit_2022_04_21"
        return sql

    @staticmethod
    @SqlTools.table_custom_condition
    def user_invitation_profit_2022_04_22(*args, **kwargs):
        """
        :return:
        """
        sql = "select * from `superex_trade`.user_invitation_profit_2022_04_22"
        return sql

    @staticmethod
    @SqlTools.table_custom_condition
    def user_invitation_profit_2022_04_23(*args, **kwargs):
        """
        :return:
        """
        sql = "select * from `superex_trade`.user_invitation_profit_2022_04_23"
        return sql

    @staticmethod
    @SqlTools.table_custom_condition
    def user_invitation_profit_2022_04_24(*args, **kwargs):
        """
        :return:
        """
        sql = "select * from `superex_trade`.user_invitation_profit_2022_04_24"
        return sql

    @staticmethod
    @SqlTools.table_custom_condition
    def user_invitation_profit_2022_04_25(*args, **kwargs):
        """
        :return:
        """
        sql = "select * from `superex_trade`.user_invitation_profit_2022_04_25"
        return sql

    @staticmethod
    @SqlTools.table_custom_condition
    def user_invitation_profit_2022_04_26(*args, **kwargs):
        """
        :return:
        """
        sql = "select * from `superex_trade`.user_invitation_profit_2022_04_26"
        return sql

    @staticmethod
    @SqlTools.table_custom_condition
    def user_invitation_profit_2022_04_27(*args, **kwargs):
        """
        :return:
        """
        sql = "select * from `superex_trade`.user_invitation_profit_2022_04_27"
        return sql

    @staticmethod
    @SqlTools.table_custom_condition
    def user_invitation_profit_activity(*args, **kwargs):
        """
        :return:
        """
        sql = "select * from `superex_trade`.user_invitation_profit_activity"
        return sql

    @staticmethod
    @SqlTools.table_custom_condition
    def user_invitation_profit_activity_copy1(*args, **kwargs):
        """
        :return:
        """
        sql = "select * from `superex_trade`.user_invitation_profit_activity_copy1"
        return sql

    @staticmethod
    @SqlTools.table_custom_condition
    def user_invitation_profit_custom(*args, **kwargs):
        """
        :return:
        """
        sql = "select * from `superex_trade`.user_invitation_profit_custom"
        return sql

    @staticmethod
    @SqlTools.table_custom_condition
    def user_invitation_rank_config(*args, **kwargs):
        """
        :return:
        """
        sql = "select * from `superex_trade`.user_invitation_rank_config"
        return sql

    @staticmethod
    @SqlTools.table_custom_condition
    def user_invitation_rank_note(*args, **kwargs):
        """
        :return:
        """
        sql = "select * from `superex_trade`.user_invitation_rank_note"
        return sql

    @staticmethod
    @SqlTools.table_custom_condition
    def user_invitation_record(*args, **kwargs):
        """
        :return:
        """
        sql = "select * from `superex_trade`.user_invitation_record"
        return sql

    @staticmethod
    @SqlTools.table_custom_condition
    def user_recharge_notes(*args, **kwargs):
        """
        :return:
        """
        sql = "select * from `superex_trade`.user_recharge_notes"
        return sql

    @staticmethod
    @SqlTools.table_custom_condition
    def user_remind(*args, **kwargs):
        """
        :return:
        """
        sql = "select * from `superex_trade`.user_remind"
        return sql

    @staticmethod
    @SqlTools.table_custom_condition
    def user_transfer_config(*args, **kwargs):
        """
        :return:
        """
        sql = "select * from `superex_trade`.user_transfer_config"
        return sql

    @staticmethod
    @SqlTools.table_custom_condition
    def user_withdraw_address(*args, **kwargs):
        """
        :return:
        """
        sql = "select * from `superex_trade`.user_withdraw_address"
        return sql

    @staticmethod
    @SqlTools.table_custom_condition
    def vip_level_config(*args, **kwargs):
        """
        :return:
        """
        sql = "select * from `superex_trade`.vip_level_config"
        return sql

    @staticmethod
    @SqlTools.table_custom_condition
    def vip_level_log(*args, **kwargs):
        """
        :return:
        """
        sql = "select * from `superex_trade`.vip_level_log"
        return sql

    @staticmethod
    @SqlTools.table_custom_condition
    def vip_level_up(*args, **kwargs):
        """
        :return:
        """
        sql = "select * from `superex_trade`.vip_level_up"
        return sql

    @staticmethod
    @SqlTools.table_custom_condition
    def wallet_authorization_config(*args, **kwargs):
        """
        :return:
        """
        sql = "select * from `superex_trade`.wallet_authorization_config"
        return sql

    @staticmethod
    @SqlTools.table_custom_condition
    def wallet_global_config(*args, **kwargs):
        """
        :return:
        """
        sql = "select * from `superex_trade`.wallet_global_config"
        return sql

    @staticmethod
    @SqlTools.table_custom_condition
    def wallet_group_config(*args, **kwargs):
        """
        :return:
        """
        sql = "select * from `superex_trade`.wallet_group_config"
        return sql

    @staticmethod
    @SqlTools.table_custom_condition
    def wallet_group_config_country(*args, **kwargs):
        """
        :return:
        """
        sql = "select * from `superex_trade`.wallet_group_config_country"
        return sql

    @staticmethod
    @SqlTools.table_custom_condition
    def wallet_statistic_data(*args, **kwargs):
        """
        :return:
        """
        sql = "select * from `superex_trade`.wallet_statistic_data"
        return sql

    @staticmethod
    @SqlTools.table_custom_condition
    def wallet_statistic_data_bak_0928(*args, **kwargs):
        """
        :return:
        """
        sql = "select * from `superex_trade`.wallet_statistic_data_bak_0928"
        return sql

    @staticmethod
    @SqlTools.table_custom_condition
    def wallet_user_config(*args, **kwargs):
        """
        :return:
        """
        sql = "select * from `superex_trade`.wallet_user_config"
        return sql

    @staticmethod
    @SqlTools.table_custom_condition
    def wallet_user_config_log(*args, **kwargs):
        """
        :return:
        """
        sql = "select * from `superex_trade`.wallet_user_config_log"
        return sql


class SuperexTradeCustom:
    """
    @ 自定义数据库查询方法
    @ 类方法由测试人员定义
    """

    @staticmethod
    @SqlTools.custom_sql
    def filter_tb_name():
        pass


if __name__ == '__main__':
    test_base = SuperexTrade()
    test_custom = SuperexTradeCustom()
    d = test_base.user_currency_order(type='in (1,11)', status='in (4,6)')
    print(d)
