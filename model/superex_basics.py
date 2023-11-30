# !/usr/bin/env python
# -*- coding: utf-8 -*-
from utils.database.mysql_control import SqlTools


class SuperexBasicsBase:
	"""
	@ 基础数据库查询方法
	@ 此类方法由脚本[generate_model_file.py]生成，不允许新增或者修改
	@ 此类方法由脚本[generate_model_file.py]生成，不允许新增或者修改
	@ 此类方法由脚本[generate_model_file.py]生成，不允许新增或者修改
	"""

	@staticmethod
	@SqlTools.table_custom_condition
	def query_area(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_basics`.area"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def query_area_bak(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_basics`.area_bak"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def query_area_currency(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_basics`.area_currency"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def query_area_currency_bak(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_basics`.area_currency_bak"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def query_email_log(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_basics`.email_log"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def query_email_template(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_basics`.email_template"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def query_file_reusable(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_basics`.file_reusable"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def query_file_upload_log(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_basics`.file_upload_log"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def query_international(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_basics`.international"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def query_international_copy1(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_basics`.international_copy1"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def query_international_temp(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_basics`.international_temp"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def query_international_template(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_basics`.international_template"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def query_language(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_basics`.language"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def query_payment(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_basics`.payment"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def query_payment_fiat(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_basics`.payment_fiat"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def query_payment_field(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_basics`.payment_field"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def query_payment_intl(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_basics`.payment_intl"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def query_phone_model(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_basics`.phone_model"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def query_sms_config(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_basics`.sms_config"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def query_sms_log(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_basics`.sms_log"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def query_sms_log_copy1(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_basics`.sms_log_copy1"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def query_sms_log_statistics(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_basics`.sms_log_statistics"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def query_sms_register_config(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_basics`.sms_register_config"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def query_sms_supplier(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_basics`.sms_supplier"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def query_sms_template(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_basics`.sms_template"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def query_spot_k_1inch_btc(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_basics`.spot_k_1inch_btc"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def query_spot_k_1inch_eth(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_basics`.spot_k_1inch_eth"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def query_spot_k_1inch_usdt(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_basics`.spot_k_1inch_usdt"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def query_spot_k_aave_btc(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_basics`.spot_k_aave_btc"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def query_spot_k_aave_eth(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_basics`.spot_k_aave_eth"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def query_spot_k_aave_usdt(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_basics`.spot_k_aave_usdt"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def query_spot_k_ach_btc(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_basics`.spot_k_ach_btc"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def query_spot_k_ach_usdt(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_basics`.spot_k_ach_usdt"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def query_spot_k_ada_btc(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_basics`.spot_k_ada_btc"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def query_spot_k_ada_usdt(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_basics`.spot_k_ada_usdt"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def query_spot_k_add_usdt(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_basics`.spot_k_add_usdt"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def query_spot_k_adoge_usdt(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_basics`.spot_k_adoge_usdt"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def query_spot_k_adx_btc(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_basics`.spot_k_adx_btc"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def query_spot_k_adx_usdt(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_basics`.spot_k_adx_usdt"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def query_spot_k_aergo_btc(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_basics`.spot_k_aergo_btc"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def query_spot_k_agix_btc(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_basics`.spot_k_agix_btc"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def query_spot_k_agld_btc(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_basics`.spot_k_agld_btc"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def query_spot_k_agld_usdt(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_basics`.spot_k_agld_usdt"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def query_spot_k_akro_btc(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_basics`.spot_k_akro_btc"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def query_spot_k_akro_usdt(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_basics`.spot_k_akro_usdt"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def query_spot_k_alcx_btc(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_basics`.spot_k_alcx_btc"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def query_spot_k_alcx_usdt(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_basics`.spot_k_alcx_usdt"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def query_spot_k_algo_btc(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_basics`.spot_k_algo_btc"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def query_spot_k_algo_usdt(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_basics`.spot_k_algo_usdt"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def query_spot_k_alice_btc(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_basics`.spot_k_alice_btc"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def query_spot_k_alice_usdt(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_basics`.spot_k_alice_usdt"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def query_spot_k_alpaca_btc(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_basics`.spot_k_alpaca_btc"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def query_spot_k_alpaca_usdt(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_basics`.spot_k_alpaca_usdt"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def query_spot_k_alpha_btc(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_basics`.spot_k_alpha_btc"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def query_spot_k_alpha_usdt(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_basics`.spot_k_alpha_usdt"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def query_spot_k_amb_btc(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_basics`.spot_k_amb_btc"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def query_spot_k_amp_btc(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_basics`.spot_k_amp_btc"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def query_spot_k_amp_usdt(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_basics`.spot_k_amp_usdt"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def query_spot_k_anc_usdt(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_basics`.spot_k_anc_usdt"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def query_spot_k_ane_usdt(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_basics`.spot_k_ane_usdt"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def query_spot_k_ankr_btc(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_basics`.spot_k_ankr_btc"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def query_spot_k_ankr_usdt(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_basics`.spot_k_ankr_usdt"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def query_spot_k_ant_btc(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_basics`.spot_k_ant_btc"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def query_spot_k_ant_usdt(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_basics`.spot_k_ant_usdt"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def query_spot_k_any_usdt(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_basics`.spot_k_any_usdt"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def query_spot_k_api3_usdt(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_basics`.spot_k_api3_usdt"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def query_spot_k_arpa_usdt(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_basics`.spot_k_arpa_usdt"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def query_spot_k_asr_usdt(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_basics`.spot_k_asr_usdt"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def query_spot_k_ata_usdt(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_basics`.spot_k_ata_usdt"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def query_spot_k_atm_usdt(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_basics`.spot_k_atm_usdt"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def query_spot_k_atom_btc(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_basics`.spot_k_atom_btc"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def query_spot_k_atom_usdt(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_basics`.spot_k_atom_usdt"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def query_spot_k_auction_usdt(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_basics`.spot_k_auction_usdt"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def query_spot_k_audio_usdt(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_basics`.spot_k_audio_usdt"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def query_spot_k_aur_usdt(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_basics`.spot_k_aur_usdt"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def query_spot_k_auto_usdt(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_basics`.spot_k_auto_usdt"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def query_spot_k_avax_btc(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_basics`.spot_k_avax_btc"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def query_spot_k_avax_usdt(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_basics`.spot_k_avax_usdt"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def query_spot_k_axs_usdt(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_basics`.spot_k_axs_usdt"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def query_spot_k_badger_btc(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_basics`.spot_k_badger_btc"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def query_spot_k_badger_usdt(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_basics`.spot_k_badger_usdt"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def query_spot_k_bake_usdt(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_basics`.spot_k_bake_usdt"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def query_spot_k_bal_btc(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_basics`.spot_k_bal_btc"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def query_spot_k_bal_usdt(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_basics`.spot_k_bal_usdt"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def query_spot_k_band_usdt(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_basics`.spot_k_band_usdt"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def query_spot_k_bar_usdt(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_basics`.spot_k_bar_usdt"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def query_spot_k_bat_btc(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_basics`.spot_k_bat_btc"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def query_spot_k_bat_usdt(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_basics`.spot_k_bat_usdt"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def query_spot_k_bch_usdt(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_basics`.spot_k_bch_usdt"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def query_spot_k_bear_usdt(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_basics`.spot_k_bear_usdt"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def query_spot_k_bel_usdt(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_basics`.spot_k_bel_usdt"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def query_spot_k_beta_usdt(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_basics`.spot_k_beta_usdt"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def query_spot_k_bgb_usdt(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_basics`.spot_k_bgb_usdt"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def query_spot_k_bico_usdt(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_basics`.spot_k_bico_usdt"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def query_spot_k_blok_usdt(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_basics`.spot_k_blok_usdt"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def query_spot_k_blz_usdt(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_basics`.spot_k_blz_usdt"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def query_spot_k_bnb_usdt(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_basics`.spot_k_bnb_usdt"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def query_spot_k_bnt_btc(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_basics`.spot_k_bnt_btc"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def query_spot_k_bnt_usdt(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_basics`.spot_k_bnt_usdt"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def query_spot_k_bnx_usdt(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_basics`.spot_k_bnx_usdt"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def query_spot_k_boba_usdt(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_basics`.spot_k_boba_usdt"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def query_spot_k_bond_usdt(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_basics`.spot_k_bond_usdt"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def query_spot_k_bonk_usdt(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_basics`.spot_k_bonk_usdt"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def query_spot_k_bora_usdt(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_basics`.spot_k_bora_usdt"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def query_spot_k_brick_usdt(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_basics`.spot_k_brick_usdt"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def query_spot_k_brise_usdt(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_basics`.spot_k_brise_usdt"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def query_spot_k_bsv_usdt(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_basics`.spot_k_bsv_usdt"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def query_spot_k_btc_usdt(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_basics`.spot_k_btc_usdt"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def query_spot_k_btcs_usdt(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_basics`.spot_k_btcs_usdt"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def query_spot_k_btcst_usdt(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_basics`.spot_k_btcst_usdt"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def query_spot_k_btm_usdt(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_basics`.spot_k_btm_usdt"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def query_spot_k_bts_usdt(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_basics`.spot_k_bts_usdt"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def query_spot_k_burger_usdt(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_basics`.spot_k_burger_usdt"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def query_spot_k_bzz_usdt(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_basics`.spot_k_bzz_usdt"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def query_spot_k_c98_usdt(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_basics`.spot_k_c98_usdt"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def query_spot_k_cake_usdt(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_basics`.spot_k_cake_usdt"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def query_spot_k_cats_usdt(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_basics`.spot_k_cats_usdt"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def query_spot_k_cb_usdt(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_basics`.spot_k_cb_usdt"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def query_spot_k_cbt_usdt(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_basics`.spot_k_cbt_usdt"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def query_spot_k_celo_usdt(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_basics`.spot_k_celo_usdt"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def query_spot_k_celr_usdt(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_basics`.spot_k_celr_usdt"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def query_spot_k_cfx_usdt(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_basics`.spot_k_cfx_usdt"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def query_spot_k_chess_usdt(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_basics`.spot_k_chess_usdt"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def query_spot_k_chr_usdt(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_basics`.spot_k_chr_usdt"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def query_spot_k_chz_btc(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_basics`.spot_k_chz_btc"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def query_spot_k_chz_usdt(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_basics`.spot_k_chz_usdt"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def query_spot_k_city_usdt(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_basics`.spot_k_city_usdt"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def query_spot_k_clv_usdt(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_basics`.spot_k_clv_usdt"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def query_spot_k_cocos_usdt(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_basics`.spot_k_cocos_usdt"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def query_spot_k_comp_btc(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_basics`.spot_k_comp_btc"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def query_spot_k_comp_usdt(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_basics`.spot_k_comp_usdt"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def query_spot_k_conv_usdt(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_basics`.spot_k_conv_usdt"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def query_spot_k_core_usdt(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_basics`.spot_k_core_usdt"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def query_spot_k_coti_usdt(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_basics`.spot_k_coti_usdt"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def query_spot_k_cqt_usdt(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_basics`.spot_k_cqt_usdt"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def query_spot_k_cro_usdt(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_basics`.spot_k_cro_usdt"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def query_spot_k_crv_btc(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_basics`.spot_k_crv_btc"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def query_spot_k_crv_eth(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_basics`.spot_k_crv_eth"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def query_spot_k_crv_usdt(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_basics`.spot_k_crv_usdt"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def query_spot_k_csas_usdt(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_basics`.spot_k_csas_usdt"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def query_spot_k_cspr_usdt(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_basics`.spot_k_cspr_usdt"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def query_spot_k_ctk_usdt(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_basics`.spot_k_ctk_usdt"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def query_spot_k_ctsi_usdt(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_basics`.spot_k_ctsi_usdt"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def query_spot_k_cvc_btc(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_basics`.spot_k_cvc_btc"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def query_spot_k_cvc_usdt(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_basics`.spot_k_cvc_usdt"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def query_spot_k_cvp_usdt(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_basics`.spot_k_cvp_usdt"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def query_spot_k_cvx_usdt(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_basics`.spot_k_cvx_usdt"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def query_spot_k_dar_usdt(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_basics`.spot_k_dar_usdt"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def query_spot_k_dash_btc(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_basics`.spot_k_dash_btc"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def query_spot_k_dash_eth(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_basics`.spot_k_dash_eth"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def query_spot_k_dash_usdt(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_basics`.spot_k_dash_usdt"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def query_spot_k_data_usdt(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_basics`.spot_k_data_usdt"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def query_spot_k_dego_usdt(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_basics`.spot_k_dego_usdt"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def query_spot_k_dent_usdt(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_basics`.spot_k_dent_usdt"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def query_spot_k_dexe_usdt(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_basics`.spot_k_dexe_usdt"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def query_spot_k_df_usdt(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_basics`.spot_k_df_usdt"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def query_spot_k_dia_usdt(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_basics`.spot_k_dia_usdt"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def query_spot_k_dnt_usdt(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_basics`.spot_k_dnt_usdt"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def query_spot_k_dock_usdt(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_basics`.spot_k_dock_usdt"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def query_spot_k_dodo_usdt(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_basics`.spot_k_dodo_usdt"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def query_spot_k_doge_btc(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_basics`.spot_k_doge_btc"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def query_spot_k_doge_eth(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_basics`.spot_k_doge_eth"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def query_spot_k_doge_usdt(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_basics`.spot_k_doge_usdt"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def query_spot_k_dogek_usdt(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_basics`.spot_k_dogek_usdt"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def query_spot_k_dogeking_usdt(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_basics`.spot_k_dogeking_usdt"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def query_spot_k_dogs_usdt(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_basics`.spot_k_dogs_usdt"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def query_spot_k_domo_usdt(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_basics`.spot_k_domo_usdt"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def query_spot_k_dora_usdt(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_basics`.spot_k_dora_usdt"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def query_spot_k_dot_btc(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_basics`.spot_k_dot_btc"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def query_spot_k_dot_eth(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_basics`.spot_k_dot_eth"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def query_spot_k_dot_usdt(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_basics`.spot_k_dot_usdt"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def query_spot_k_dpad_usdt(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_basics`.spot_k_dpad_usdt"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def query_spot_k_drep_usdt(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_basics`.spot_k_drep_usdt"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def query_spot_k_dusk_usdt(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_basics`.spot_k_dusk_usdt"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def query_spot_k_dydx_usdt(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_basics`.spot_k_dydx_usdt"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def query_spot_k_efi_usdt(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_basics`.spot_k_efi_usdt"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def query_spot_k_egld_usdt(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_basics`.spot_k_egld_usdt"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def query_spot_k_elf_usdt(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_basics`.spot_k_elf_usdt"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def query_spot_k_elon_usdt(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_basics`.spot_k_elon_usdt"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def query_spot_k_enj_btc(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_basics`.spot_k_enj_btc"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def query_spot_k_enj_usdt(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_basics`.spot_k_enj_usdt"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def query_spot_k_ens_usdt(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_basics`.spot_k_ens_usdt"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def query_spot_k_eos_btc(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_basics`.spot_k_eos_btc"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def query_spot_k_eos_eth(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_basics`.spot_k_eos_eth"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def query_spot_k_eos_usdt(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_basics`.spot_k_eos_usdt"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def query_spot_k_eps_usdt(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_basics`.spot_k_eps_usdt"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def query_spot_k_ern_usdt(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_basics`.spot_k_ern_usdt"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def query_spot_k_et_usdt(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_basics`.spot_k_et_usdt"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def query_spot_k_etc_usdt(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_basics`.spot_k_etc_usdt"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def query_spot_k_eternal_usdt(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_basics`.spot_k_eternal_usdt"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def query_spot_k_eth_btc(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_basics`.spot_k_eth_btc"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def query_spot_k_eth_usdt(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_basics`.spot_k_eth_usdt"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def query_spot_k_ethw_usdt(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_basics`.spot_k_ethw_usdt"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def query_spot_k_farm_usdt(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_basics`.spot_k_farm_usdt"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def query_spot_k_fenomy_usdt(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_basics`.spot_k_fenomy_usdt"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def query_spot_k_fet_usdt(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_basics`.spot_k_fet_usdt"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def query_spot_k_fida_usdt(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_basics`.spot_k_fida_usdt"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def query_spot_k_fil_btc(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_basics`.spot_k_fil_btc"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def query_spot_k_fil_eth(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_basics`.spot_k_fil_eth"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def query_spot_k_fil_usdt(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_basics`.spot_k_fil_usdt"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def query_spot_k_fis_usdt(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_basics`.spot_k_fis_usdt"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def query_spot_k_fish_usdt(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_basics`.spot_k_fish_usdt"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def query_spot_k_flm_usdt(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_basics`.spot_k_flm_usdt"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def query_spot_k_flow_usdt(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_basics`.spot_k_flow_usdt"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def query_spot_k_for_usdt(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_basics`.spot_k_for_usdt"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def query_spot_k_forth_usdt(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_basics`.spot_k_forth_usdt"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def query_spot_k_foxs_usdt(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_basics`.spot_k_foxs_usdt"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def query_spot_k_fram_usdt(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_basics`.spot_k_fram_usdt"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def query_spot_k_front_usdt(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_basics`.spot_k_front_usdt"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def query_spot_k_ftm_usdt(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_basics`.spot_k_ftm_usdt"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def query_spot_k_ftt_usdt(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_basics`.spot_k_ftt_usdt"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def query_spot_k_fun_usdt(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_basics`.spot_k_fun_usdt"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def query_spot_k_fxs_usdt(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_basics`.spot_k_fxs_usdt"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def query_spot_k_gala_usdt(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_basics`.spot_k_gala_usdt"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def query_spot_k_gf_usdt(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_basics`.spot_k_gf_usdt"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def query_spot_k_ghst_usdt(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_basics`.spot_k_ghst_usdt"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def query_spot_k_gmee_usdt(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_basics`.spot_k_gmee_usdt"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def query_spot_k_gno_usdt(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_basics`.spot_k_gno_usdt"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def query_spot_k_gods_usdt(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_basics`.spot_k_gods_usdt"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def query_spot_k_gq_usdt(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_basics`.spot_k_gq_usdt"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def query_spot_k_grok_usdt(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_basics`.spot_k_grok_usdt"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def query_spot_k_grt_btc(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_basics`.spot_k_grt_btc"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def query_spot_k_grt_usdt(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_basics`.spot_k_grt_usdt"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def query_spot_k_gt_usdt(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_basics`.spot_k_gt_usdt"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def query_spot_k_gtc_usdt(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_basics`.spot_k_gtc_usdt"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def query_spot_k_gto_usdt(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_basics`.spot_k_gto_usdt"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def query_spot_k_haha_usdt(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_basics`.spot_k_haha_usdt"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def query_spot_k_hbar_usdt(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_basics`.spot_k_hbar_usdt"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def query_spot_k_hero_usdt(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_basics`.spot_k_hero_usdt"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def query_spot_k_high_usdt(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_basics`.spot_k_high_usdt"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def query_spot_k_hot_usdt(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_basics`.spot_k_hot_usdt"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def query_spot_k_ibtc_usdt(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_basics`.spot_k_ibtc_usdt"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def query_spot_k_icp_usdt(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_basics`.spot_k_icp_usdt"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def query_spot_k_idex_usdt(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_basics`.spot_k_idex_usdt"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def query_spot_k_ido_usdt(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_basics`.spot_k_ido_usdt"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def query_spot_k_ilv_usdt(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_basics`.spot_k_ilv_usdt"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def query_spot_k_imx_usdt(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_basics`.spot_k_imx_usdt"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def query_spot_k_inj_usdt(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_basics`.spot_k_inj_usdt"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def query_spot_k_iost_usdt(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_basics`.spot_k_iost_usdt"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def query_spot_k_iota_usdt(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_basics`.spot_k_iota_usdt"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def query_spot_k_iotx_usdt(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_basics`.spot_k_iotx_usdt"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def query_spot_k_jasmy_usdt(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_basics`.spot_k_jasmy_usdt"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def query_spot_k_joe_usdt(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_basics`.spot_k_joe_usdt"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def query_spot_k_jst_usdt(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_basics`.spot_k_jst_usdt"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def query_spot_k_juv_usdt(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_basics`.spot_k_juv_usdt"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def query_spot_k_kat_usdt(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_basics`.spot_k_kat_usdt"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def query_spot_k_kava_usdt(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_basics`.spot_k_kava_usdt"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def query_spot_k_key_usdt(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_basics`.spot_k_key_usdt"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def query_spot_k_knc_btc(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_basics`.spot_k_knc_btc"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def query_spot_k_knc_usdt(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_basics`.spot_k_knc_usdt"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def query_spot_k_kp3r_usdt(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_basics`.spot_k_kp3r_usdt"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def query_spot_k_ksm_usdt(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_basics`.spot_k_ksm_usdt"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def query_spot_k_lat_usdt(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_basics`.spot_k_lat_usdt"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def query_spot_k_lbk_usdt(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_basics`.spot_k_lbk_usdt"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def query_spot_k_lina_usdt(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_basics`.spot_k_lina_usdt"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def query_spot_k_link_btc(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_basics`.spot_k_link_btc"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def query_spot_k_link_eth(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_basics`.spot_k_link_eth"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def query_spot_k_link_usdt(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_basics`.spot_k_link_usdt"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def query_spot_k_lion_usdt(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_basics`.spot_k_lion_usdt"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def query_spot_k_lit_usdt(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_basics`.spot_k_lit_usdt"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def query_spot_k_loka_usdt(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_basics`.spot_k_loka_usdt"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def query_spot_k_lon_usdt(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_basics`.spot_k_lon_usdt"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def query_spot_k_lpt_usdt(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_basics`.spot_k_lpt_usdt"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def query_spot_k_lrc_btc(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_basics`.spot_k_lrc_btc"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def query_spot_k_lrc_usdt(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_basics`.spot_k_lrc_usdt"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def query_spot_k_ltc_btc(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_basics`.spot_k_ltc_btc"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def query_spot_k_ltc_eth(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_basics`.spot_k_ltc_eth"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def query_spot_k_ltc_usdt(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_basics`.spot_k_ltc_usdt"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def query_spot_k_lto_usdt(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_basics`.spot_k_lto_usdt"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def query_spot_k_luna_btc(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_basics`.spot_k_luna_btc"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def query_spot_k_luna_usdt(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_basics`.spot_k_luna_usdt"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def query_spot_k_lus_usdt(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_basics`.spot_k_lus_usdt"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def query_spot_k_magic_usdt(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_basics`.spot_k_magic_usdt"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def query_spot_k_mana_btc(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_basics`.spot_k_mana_btc"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def query_spot_k_mana_eth(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_basics`.spot_k_mana_eth"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def query_spot_k_mana_usdt(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_basics`.spot_k_mana_usdt"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def query_spot_k_mask_usdt(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_basics`.spot_k_mask_usdt"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def query_spot_k_matic_usdt(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_basics`.spot_k_matic_usdt"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def query_spot_k_mbox_usdt(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_basics`.spot_k_mbox_usdt"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def query_spot_k_mc_usdt(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_basics`.spot_k_mc_usdt"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def query_spot_k_mdao_usdt(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_basics`.spot_k_mdao_usdt"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def query_spot_k_mdx_usdt(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_basics`.spot_k_mdx_usdt"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def query_spot_k_metis_usdt(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_basics`.spot_k_metis_usdt"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def query_spot_k_mft_usdt(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_basics`.spot_k_mft_usdt"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def query_spot_k_mina_usdt(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_basics`.spot_k_mina_usdt"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def query_spot_k_mir_usdt(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_basics`.spot_k_mir_usdt"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def query_spot_k_mith_usdt(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_basics`.spot_k_mith_usdt"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def query_spot_k_mkr_btc(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_basics`.spot_k_mkr_btc"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def query_spot_k_mkr_eth(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_basics`.spot_k_mkr_eth"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def query_spot_k_mkr_usdt(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_basics`.spot_k_mkr_usdt"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def query_spot_k_mln_usdt(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_basics`.spot_k_mln_usdt"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def query_spot_k_mmss_usdt(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_basics`.spot_k_mmss_usdt"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def query_spot_k_mnt_btc(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_basics`.spot_k_mnt_btc"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def query_spot_k_mnt_usdt(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_basics`.spot_k_mnt_usdt"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def query_spot_k_mntbrc20_usdt(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_basics`.spot_k_mntbrc20_usdt"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def query_spot_k_mtl_usdt(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_basics`.spot_k_mtl_usdt"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def query_spot_k_mx_usdt(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_basics`.spot_k_mx_usdt"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def query_spot_k_mxbrc20_usdt(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_basics`.spot_k_mxbrc20_usdt"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def query_spot_k_near_usdt(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_basics`.spot_k_near_usdt"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def query_spot_k_neo_usdt(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_basics`.spot_k_neo_usdt"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def query_spot_k_nft_usdt(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_basics`.spot_k_nft_usdt"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def query_spot_k_nkn_usdt(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_basics`.spot_k_nkn_usdt"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def query_spot_k_nmr_usdt(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_basics`.spot_k_nmr_usdt"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def query_spot_k_ocean_usdt(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_basics`.spot_k_ocean_usdt"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def query_spot_k_og_usdt(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_basics`.spot_k_og_usdt"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def query_spot_k_ogn_usdt(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_basics`.spot_k_ogn_usdt"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def query_spot_k_okb_btc(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_basics`.spot_k_okb_btc"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def query_spot_k_okb_eth(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_basics`.spot_k_okb_eth"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def query_spot_k_okb_usdt(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_basics`.spot_k_okb_usdt"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def query_spot_k_om_usdt(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_basics`.spot_k_om_usdt"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def query_spot_k_omg_btc(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_basics`.spot_k_omg_btc"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def query_spot_k_omg_usdt(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_basics`.spot_k_omg_usdt"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def query_spot_k_one_usdt(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_basics`.spot_k_one_usdt"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def query_spot_k_ont_usdt(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_basics`.spot_k_ont_usdt"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def query_spot_k_ooki_usdt(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_basics`.spot_k_ooki_usdt"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def query_spot_k_op_usdt(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_basics`.spot_k_op_usdt"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def query_spot_k_ordi_usdt(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_basics`.spot_k_ordi_usdt"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def query_spot_k_orkl_usdt(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_basics`.spot_k_orkl_usdt"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def query_spot_k_orn_usdt(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_basics`.spot_k_orn_usdt"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def query_spot_k_oxbt_usdt(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_basics`.spot_k_oxbt_usdt"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def query_spot_k_oxt_usdt(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_basics`.spot_k_oxt_usdt"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def query_spot_k_paxg_usdt(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_basics`.spot_k_paxg_usdt"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def query_spot_k_people_usdt(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_basics`.spot_k_people_usdt"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def query_spot_k_pepe2_usdt(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_basics`.spot_k_pepe2_usdt"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def query_spot_k_pepe_usdt(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_basics`.spot_k_pepe_usdt"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def query_spot_k_perl_usdt(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_basics`.spot_k_perl_usdt"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def query_spot_k_perp_usdt(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_basics`.spot_k_perp_usdt"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def query_spot_k_pha_usdt(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_basics`.spot_k_pha_usdt"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def query_spot_k_pigs_usdt(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_basics`.spot_k_pigs_usdt"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def query_spot_k_piin_usdt(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_basics`.spot_k_piin_usdt"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def query_spot_k_pla_usdt(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_basics`.spot_k_pla_usdt"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def query_spot_k_pnt_usdt(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_basics`.spot_k_pnt_usdt"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def query_spot_k_pols_usdt(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_basics`.spot_k_pols_usdt"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def query_spot_k_poly_usdt(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_basics`.spot_k_poly_usdt"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def query_spot_k_pond_usdt(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_basics`.spot_k_pond_usdt"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def query_spot_k_porto_usdt(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_basics`.spot_k_porto_usdt"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def query_spot_k_powr_usdt(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_basics`.spot_k_powr_usdt"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def query_spot_k_psg_usdt(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_basics`.spot_k_psg_usdt"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def query_spot_k_pstake_usdt(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_basics`.spot_k_pstake_usdt"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def query_spot_k_pundix_usdt(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_basics`.spot_k_pundix_usdt"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def query_spot_k_pyr_usdt(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_basics`.spot_k_pyr_usdt"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def query_spot_k_qi_usdt(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_basics`.spot_k_qi_usdt"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def query_spot_k_qlc_usdt(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_basics`.spot_k_qlc_usdt"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def query_spot_k_qnt_usdt(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_basics`.spot_k_qnt_usdt"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def query_spot_k_qtum_usdt(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_basics`.spot_k_qtum_usdt"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def query_spot_k_quick_usdt(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_basics`.spot_k_quick_usdt"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def query_spot_k_rad_usdt(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_basics`.spot_k_rad_usdt"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def query_spot_k_ramp_usdt(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_basics`.spot_k_ramp_usdt"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def query_spot_k_rare_usdt(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_basics`.spot_k_rare_usdt"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def query_spot_k_ratsbrc20_usdt(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_basics`.spot_k_ratsbrc20_usdt"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def query_spot_k_ray_usdt(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_basics`.spot_k_ray_usdt"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def query_spot_k_rdex_usdt(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_basics`.spot_k_rdex_usdt"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def query_spot_k_reef_usdt(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_basics`.spot_k_reef_usdt"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def query_spot_k_ren_btc(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_basics`.spot_k_ren_btc"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def query_spot_k_ren_usdt(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_basics`.spot_k_ren_usdt"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def query_spot_k_rep_usdt(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_basics`.spot_k_rep_usdt"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def query_spot_k_req_usdt(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_basics`.spot_k_req_usdt"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def query_spot_k_revv_usdt(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_basics`.spot_k_revv_usdt"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def query_spot_k_rgt_usdt(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_basics`.spot_k_rgt_usdt"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def query_spot_k_rif_usdt(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_basics`.spot_k_rif_usdt"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def query_spot_k_rlc_usdt(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_basics`.spot_k_rlc_usdt"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def query_spot_k_rnd_usdt(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_basics`.spot_k_rnd_usdt"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def query_spot_k_rndr_usdt(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_basics`.spot_k_rndr_usdt"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def query_spot_k_roup_usdt(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_basics`.spot_k_roup_usdt"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def query_spot_k_rsr_btc(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_basics`.spot_k_rsr_btc"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def query_spot_k_rsr_usdt(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_basics`.spot_k_rsr_usdt"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def query_spot_k_rss3_usdt(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_basics`.spot_k_rss3_usdt"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def query_spot_k_rvn_usdt(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_basics`.spot_k_rvn_usdt"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def query_spot_k_saitama_usdt(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_basics`.spot_k_saitama_usdt"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def query_spot_k_sand_usdt(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_basics`.spot_k_sand_usdt"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def query_spot_k_santos_usdt(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_basics`.spot_k_santos_usdt"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def query_spot_k_sats_usdt(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_basics`.spot_k_sats_usdt"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def query_spot_k_sc_usdt(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_basics`.spot_k_sc_usdt"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def query_spot_k_sea_usdt(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_basics`.spot_k_sea_usdt"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def query_spot_k_sfp_usdt(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_basics`.spot_k_sfp_usdt"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def query_spot_k_shib_usdt(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_basics`.spot_k_shib_usdt"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def query_spot_k_shibbrc20_usdt(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_basics`.spot_k_shibbrc20_usdt"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def query_spot_k_sis_usdt(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_basics`.spot_k_sis_usdt"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def query_spot_k_skl_usdt(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_basics`.spot_k_skl_usdt"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def query_spot_k_slp_usdt(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_basics`.spot_k_slp_usdt"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def query_spot_k_snx_eth(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_basics`.spot_k_snx_eth"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def query_spot_k_snx_usdt(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_basics`.spot_k_snx_usdt"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def query_spot_k_soca_usdt(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_basics`.spot_k_soca_usdt"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def query_spot_k_sol_btc(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_basics`.spot_k_sol_btc"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def query_spot_k_sol_usdt(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_basics`.spot_k_sol_usdt"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def query_spot_k_spell_usdt(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_basics`.spot_k_spell_usdt"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def query_spot_k_srm_btc(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_basics`.spot_k_srm_btc"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def query_spot_k_srm_usdt(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_basics`.spot_k_srm_usdt"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def query_spot_k_ssg_usdt(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_basics`.spot_k_ssg_usdt"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def query_spot_k_sss_usdt(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_basics`.spot_k_sss_usdt"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def query_spot_k_starl_usdt(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_basics`.spot_k_starl_usdt"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def query_spot_k_stas_usdt(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_basics`.spot_k_stas_usdt"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def query_spot_k_stmx_usdt(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_basics`.spot_k_stmx_usdt"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def query_spot_k_storj_usdt(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_basics`.spot_k_storj_usdt"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def query_spot_k_stpt_usdt(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_basics`.spot_k_stpt_usdt"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def query_spot_k_stst_usdt(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_basics`.spot_k_stst_usdt"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def query_spot_k_sun_usdt(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_basics`.spot_k_sun_usdt"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def query_spot_k_super_usdt(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_basics`.spot_k_super_usdt"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def query_spot_k_sushi_eth(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_basics`.spot_k_sushi_eth"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def query_spot_k_sushi_usdt(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_basics`.spot_k_sushi_usdt"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def query_spot_k_swrv_usdt(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_basics`.spot_k_swrv_usdt"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def query_spot_k_sxp_usdt(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_basics`.spot_k_sxp_usdt"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def query_spot_k_tct_usdt(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_basics`.spot_k_tct_usdt"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def query_spot_k_theta_usdt(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_basics`.spot_k_theta_usdt"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def query_spot_k_tko_usdt(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_basics`.spot_k_tko_usdt"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def query_spot_k_tlm_usdt(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_basics`.spot_k_tlm_usdt"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def query_spot_k_tomo_usdt(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_basics`.spot_k_tomo_usdt"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def query_spot_k_toncoin_usdt(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_basics`.spot_k_toncoin_usdt"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def query_spot_k_torn_usdt(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_basics`.spot_k_torn_usdt"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def query_spot_k_trb_usdt(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_basics`.spot_k_trb_usdt"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def query_spot_k_tribe_usdt(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_basics`.spot_k_tribe_usdt"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def query_spot_k_tru_usdt(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_basics`.spot_k_tru_usdt"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def query_spot_k_trx_btc(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_basics`.spot_k_trx_btc"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def query_spot_k_trx_eth(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_basics`.spot_k_trx_eth"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def query_spot_k_trx_usdt(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_basics`.spot_k_trx_usdt"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def query_spot_k_tscs_usdt(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_basics`.spot_k_tscs_usdt"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def query_spot_k_tscstrc20_usdt(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_basics`.spot_k_tscstrc20_usdt"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def query_spot_k_turbo_usdt(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_basics`.spot_k_turbo_usdt"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def query_spot_k_tvk_usdt(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_basics`.spot_k_tvk_usdt"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def query_spot_k_twt_usdt(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_basics`.spot_k_twt_usdt"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def query_spot_k_uma_usdt(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_basics`.spot_k_uma_usdt"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def query_spot_k_umee_usdt(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_basics`.spot_k_umee_usdt"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def query_spot_k_unfi_usdt(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_basics`.spot_k_unfi_usdt"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def query_spot_k_uni_btc(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_basics`.spot_k_uni_btc"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def query_spot_k_uni_eth(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_basics`.spot_k_uni_eth"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def query_spot_k_uni_usdt(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_basics`.spot_k_uni_usdt"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def query_spot_k_utk_usdt(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_basics`.spot_k_utk_usdt"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def query_spot_k_vcg_usdt(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_basics`.spot_k_vcg_usdt"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def query_spot_k_vcnt_usdt(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_basics`.spot_k_vcnt_usdt"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def query_spot_k_vet_usdt(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_basics`.spot_k_vet_usdt"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def query_spot_k_vgx_usdt(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_basics`.spot_k_vgx_usdt"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def query_spot_k_vidt_usdt(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_basics`.spot_k_vidt_usdt"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def query_spot_k_voxel_usdt(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_basics`.spot_k_voxel_usdt"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def query_spot_k_waves_usdt(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_basics`.spot_k_waves_usdt"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def query_spot_k_waxp_usdt(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_basics`.spot_k_waxp_usdt"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def query_spot_k_whee_usdt(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_basics`.spot_k_whee_usdt"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def query_spot_k_wilds_usdt(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_basics`.spot_k_wilds_usdt"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def query_spot_k_win_usdt(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_basics`.spot_k_win_usdt"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def query_spot_k_wncg_usdt(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_basics`.spot_k_wncg_usdt"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def query_spot_k_wnxm_usdt(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_basics`.spot_k_wnxm_usdt"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def query_spot_k_woo_usdt(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_basics`.spot_k_woo_usdt"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def query_spot_k_wtc_usdt(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_basics`.spot_k_wtc_usdt"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def query_spot_k_x2y2_usdt(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_basics`.spot_k_x2y2_usdt"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def query_spot_k_x_usdt(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_basics`.spot_k_x_usdt"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def query_spot_k_xch_usdt(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_basics`.spot_k_xch_usdt"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def query_spot_k_xec_usdt(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_basics`.spot_k_xec_usdt"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def query_spot_k_xem_usdt(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_basics`.spot_k_xem_usdt"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def query_spot_k_xlm_usdt(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_basics`.spot_k_xlm_usdt"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def query_spot_k_xmr_usdt(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_basics`.spot_k_xmr_usdt"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def query_spot_k_xrp_btc(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_basics`.spot_k_xrp_btc"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def query_spot_k_xrp_eth(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_basics`.spot_k_xrp_eth"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def query_spot_k_xrp_usdt(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_basics`.spot_k_xrp_usdt"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def query_spot_k_xtz_usdt(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_basics`.spot_k_xtz_usdt"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def query_spot_k_xvs_usdt(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_basics`.spot_k_xvs_usdt"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def query_spot_k_yfi_btc(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_basics`.spot_k_yfi_btc"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def query_spot_k_yfi_eth(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_basics`.spot_k_yfi_eth"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def query_spot_k_yfi_usdt(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_basics`.spot_k_yfi_usdt"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def query_spot_k_yfii_usdt(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_basics`.spot_k_yfii_usdt"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def query_spot_k_ygg_usdt(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_basics`.spot_k_ygg_usdt"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def query_spot_k_zec_usdt(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_basics`.spot_k_zec_usdt"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def query_spot_k_zen_usdt(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_basics`.spot_k_zen_usdt"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def query_spot_k_zil_usdt(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_basics`.spot_k_zil_usdt"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def query_spot_k_zrx_btc(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_basics`.spot_k_zrx_btc"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def query_spot_k_zrx_eth(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_basics`.spot_k_zrx_eth"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def query_spot_k_zrx_usdt(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_basics`.spot_k_zrx_usdt"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def query_swap_k_1inch_usdt(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_basics`.swap_k_1inch_usdt"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def query_swap_k_aave_usdt(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_basics`.swap_k_aave_usdt"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def query_swap_k_ada_usdt(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_basics`.swap_k_ada_usdt"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def query_swap_k_agld_usdt(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_basics`.swap_k_agld_usdt"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def query_swap_k_algo_usdt(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_basics`.swap_k_algo_usdt"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def query_swap_k_alpha_usdt(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_basics`.swap_k_alpha_usdt"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def query_swap_k_anc_usdt(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_basics`.swap_k_anc_usdt"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def query_swap_k_ant_usdt(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_basics`.swap_k_ant_usdt"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def query_swap_k_atom_usdt(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_basics`.swap_k_atom_usdt"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def query_swap_k_avax_usdt(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_basics`.swap_k_avax_usdt"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def query_swap_k_axs_usdt(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_basics`.swap_k_axs_usdt"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def query_swap_k_babydoge_usdt(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_basics`.swap_k_babydoge_usdt"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def query_swap_k_badger_usdt(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_basics`.swap_k_badger_usdt"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def query_swap_k_bal_usdt(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_basics`.swap_k_bal_usdt"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def query_swap_k_band_usdt(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_basics`.swap_k_band_usdt"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def query_swap_k_bat_usdt(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_basics`.swap_k_bat_usdt"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def query_swap_k_bch_usdt(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_basics`.swap_k_bch_usdt"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def query_swap_k_bico_usdt(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_basics`.swap_k_bico_usdt"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def query_swap_k_blok_usdt(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_basics`.swap_k_blok_usdt"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def query_swap_k_bnt_usdt(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_basics`.swap_k_bnt_usdt"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def query_swap_k_bsv_usdt(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_basics`.swap_k_bsv_usdt"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def query_swap_k_btc_usdt(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_basics`.swap_k_btc_usdt"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def query_swap_k_btm_usdt(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_basics`.swap_k_btm_usdt"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def query_swap_k_bzz_usdt(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_basics`.swap_k_bzz_usdt"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def query_swap_k_cake_usdt(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_basics`.swap_k_cake_usdt"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def query_swap_k_celo_usdt(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_basics`.swap_k_celo_usdt"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def query_swap_k_cfx_usdt(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_basics`.swap_k_cfx_usdt"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def query_swap_k_chz_usdt(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_basics`.swap_k_chz_usdt"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def query_swap_k_comp_usdt(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_basics`.swap_k_comp_usdt"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def query_swap_k_conv_usdt(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_basics`.swap_k_conv_usdt"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def query_swap_k_core_usdt(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_basics`.swap_k_core_usdt"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def query_swap_k_cqt_usdt(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_basics`.swap_k_cqt_usdt"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def query_swap_k_cro_usdt(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_basics`.swap_k_cro_usdt"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def query_swap_k_crv_usdt(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_basics`.swap_k_crv_usdt"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def query_swap_k_cspr_usdt(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_basics`.swap_k_cspr_usdt"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def query_swap_k_cvc_usdt(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_basics`.swap_k_cvc_usdt"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def query_swap_k_dash_usdt(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_basics`.swap_k_dash_usdt"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def query_swap_k_doge_usdt(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_basics`.swap_k_doge_usdt"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def query_swap_k_dora_usdt(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_basics`.swap_k_dora_usdt"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def query_swap_k_dot_usdt(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_basics`.swap_k_dot_usdt"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def query_swap_k_dydx_usdt(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_basics`.swap_k_dydx_usdt"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def query_swap_k_efi_usdt(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_basics`.swap_k_efi_usdt"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def query_swap_k_egld_usdt(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_basics`.swap_k_egld_usdt"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def query_swap_k_elon_usdt(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_basics`.swap_k_elon_usdt"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def query_swap_k_enj_usdt(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_basics`.swap_k_enj_usdt"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def query_swap_k_ens_usdt(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_basics`.swap_k_ens_usdt"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def query_swap_k_eos_usdt(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_basics`.swap_k_eos_usdt"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def query_swap_k_etc_usdt(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_basics`.swap_k_etc_usdt"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def query_swap_k_eth_usdt(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_basics`.swap_k_eth_usdt"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def query_swap_k_ethw_usdt(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_basics`.swap_k_ethw_usdt"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def query_swap_k_fil_usdt(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_basics`.swap_k_fil_usdt"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def query_swap_k_flm_usdt(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_basics`.swap_k_flm_usdt"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def query_swap_k_ftm_usdt(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_basics`.swap_k_ftm_usdt"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def query_swap_k_gala_usdt(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_basics`.swap_k_gala_usdt"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def query_swap_k_gods_usdt(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_basics`.swap_k_gods_usdt"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def query_swap_k_grt_usdt(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_basics`.swap_k_grt_usdt"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def query_swap_k_icp_usdt(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_basics`.swap_k_icp_usdt"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def query_swap_k_imx_usdt(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_basics`.swap_k_imx_usdt"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def query_swap_k_iost_usdt(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_basics`.swap_k_iost_usdt"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def query_swap_k_iota_usdt(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_basics`.swap_k_iota_usdt"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def query_swap_k_jst_usdt(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_basics`.swap_k_jst_usdt"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def query_swap_k_kishu_usdt(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_basics`.swap_k_kishu_usdt"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def query_swap_k_knc_usdt(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_basics`.swap_k_knc_usdt"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def query_swap_k_ksm_usdt(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_basics`.swap_k_ksm_usdt"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def query_swap_k_lat_usdt(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_basics`.swap_k_lat_usdt"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def query_swap_k_link_usdt(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_basics`.swap_k_link_usdt"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def query_swap_k_lon_usdt(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_basics`.swap_k_lon_usdt"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def query_swap_k_lpt_usdt(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_basics`.swap_k_lpt_usdt"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def query_swap_k_lrc_usdt(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_basics`.swap_k_lrc_usdt"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def query_swap_k_ltc_usdt(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_basics`.swap_k_ltc_usdt"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def query_swap_k_luna_usdt(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_basics`.swap_k_luna_usdt"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def query_swap_k_mana_usdt(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_basics`.swap_k_mana_usdt"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def query_swap_k_mask_usdt(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_basics`.swap_k_mask_usdt"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def query_swap_k_matic_usdt(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_basics`.swap_k_matic_usdt"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def query_swap_k_mina_usdt(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_basics`.swap_k_mina_usdt"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def query_swap_k_mir_usdt(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_basics`.swap_k_mir_usdt"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def query_swap_k_mkr_usdt(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_basics`.swap_k_mkr_usdt"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def query_swap_k_near_usdt(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_basics`.swap_k_near_usdt"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def query_swap_k_neo_usdt(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_basics`.swap_k_neo_usdt"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def query_swap_k_nft_usdt(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_basics`.swap_k_nft_usdt"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def query_swap_k_omg_usdt(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_basics`.swap_k_omg_usdt"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def query_swap_k_ont_usdt(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_basics`.swap_k_ont_usdt"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def query_swap_k_ordi_usdt(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_basics`.swap_k_ordi_usdt"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def query_swap_k_people_usdt(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_basics`.swap_k_people_usdt"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def query_swap_k_pepe_usdt(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_basics`.swap_k_pepe_usdt"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def query_swap_k_perp_usdt(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_basics`.swap_k_perp_usdt"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def query_swap_k_qtum_usdt(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_basics`.swap_k_qtum_usdt"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def query_swap_k_ren_usdt(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_basics`.swap_k_ren_usdt"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def query_swap_k_rsr_usdt(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_basics`.swap_k_rsr_usdt"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def query_swap_k_rvn_usdt(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_basics`.swap_k_rvn_usdt"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def query_swap_k_sand_usdt(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_basics`.swap_k_sand_usdt"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def query_swap_k_sc_usdt(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_basics`.swap_k_sc_usdt"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def query_swap_k_shib_usdt(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_basics`.swap_k_shib_usdt"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def query_swap_k_slp_usdt(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_basics`.swap_k_slp_usdt"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def query_swap_k_snx_usdt(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_basics`.swap_k_snx_usdt"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def query_swap_k_sol_usdt(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_basics`.swap_k_sol_usdt"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def query_swap_k_srm_usdt(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_basics`.swap_k_srm_usdt"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def query_swap_k_starl_usdt(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_basics`.swap_k_starl_usdt"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def query_swap_k_storj_usdt(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_basics`.swap_k_storj_usdt"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def query_swap_k_sun_usdt(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_basics`.swap_k_sun_usdt"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def query_swap_k_sushi_usdt(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_basics`.swap_k_sushi_usdt"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def query_swap_k_swrv_usdt(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_basics`.swap_k_swrv_usdt"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def query_swap_k_theta_usdt(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_basics`.swap_k_theta_usdt"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def query_swap_k_toncoin_usdt(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_basics`.swap_k_toncoin_usdt"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def query_swap_k_torn_usdt(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_basics`.swap_k_torn_usdt"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def query_swap_k_trb_usdt(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_basics`.swap_k_trb_usdt"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def query_swap_k_trx_usdt(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_basics`.swap_k_trx_usdt"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def query_swap_k_uma_usdt(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_basics`.swap_k_uma_usdt"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def query_swap_k_uni_usdt(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_basics`.swap_k_uni_usdt"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def query_swap_k_waves_usdt(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_basics`.swap_k_waves_usdt"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def query_swap_k_wncg_usdt(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_basics`.swap_k_wncg_usdt"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def query_swap_k_wnxm_usdt(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_basics`.swap_k_wnxm_usdt"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def query_swap_k_xch_usdt(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_basics`.swap_k_xch_usdt"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def query_swap_k_xem_usdt(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_basics`.swap_k_xem_usdt"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def query_swap_k_xlm_usdt(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_basics`.swap_k_xlm_usdt"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def query_swap_k_xmr_usdt(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_basics`.swap_k_xmr_usdt"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def query_swap_k_xrp_usdt(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_basics`.swap_k_xrp_usdt"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def query_swap_k_xtz_usdt(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_basics`.swap_k_xtz_usdt"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def query_swap_k_yfi_usdt(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_basics`.swap_k_yfi_usdt"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def query_swap_k_yfii_usdt(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_basics`.swap_k_yfii_usdt"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def query_swap_k_ygg_usdt(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_basics`.swap_k_ygg_usdt"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def query_swap_k_zec_usdt(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_basics`.swap_k_zec_usdt"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def query_swap_k_zen_usdt(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_basics`.swap_k_zen_usdt"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def query_swap_k_zil_usdt(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_basics`.swap_k_zil_usdt"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def query_swap_k_zrx_usdt(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_basics`.swap_k_zrx_usdt"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def query_swap_mark_k_1inch_usdt(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_basics`.swap_mark_k_1inch_usdt"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def query_swap_mark_k_aave_usdt(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_basics`.swap_mark_k_aave_usdt"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def query_swap_mark_k_ada_usdt(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_basics`.swap_mark_k_ada_usdt"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def query_swap_mark_k_agld_usdt(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_basics`.swap_mark_k_agld_usdt"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def query_swap_mark_k_algo_usdt(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_basics`.swap_mark_k_algo_usdt"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def query_swap_mark_k_alpha_usdt(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_basics`.swap_mark_k_alpha_usdt"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def query_swap_mark_k_anc_usdt(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_basics`.swap_mark_k_anc_usdt"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def query_swap_mark_k_ant_usdt(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_basics`.swap_mark_k_ant_usdt"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def query_swap_mark_k_atom_usdt(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_basics`.swap_mark_k_atom_usdt"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def query_swap_mark_k_avax_usdt(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_basics`.swap_mark_k_avax_usdt"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def query_swap_mark_k_axs_usdt(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_basics`.swap_mark_k_axs_usdt"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def query_swap_mark_k_babydoge_usdt(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_basics`.swap_mark_k_babydoge_usdt"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def query_swap_mark_k_badger_usdt(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_basics`.swap_mark_k_badger_usdt"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def query_swap_mark_k_bal_usdt(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_basics`.swap_mark_k_bal_usdt"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def query_swap_mark_k_band_usdt(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_basics`.swap_mark_k_band_usdt"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def query_swap_mark_k_bat_usdt(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_basics`.swap_mark_k_bat_usdt"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def query_swap_mark_k_bch_usdt(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_basics`.swap_mark_k_bch_usdt"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def query_swap_mark_k_bico_usdt(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_basics`.swap_mark_k_bico_usdt"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def query_swap_mark_k_blok_usdt(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_basics`.swap_mark_k_blok_usdt"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def query_swap_mark_k_bnt_usdt(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_basics`.swap_mark_k_bnt_usdt"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def query_swap_mark_k_bsv_usdt(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_basics`.swap_mark_k_bsv_usdt"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def query_swap_mark_k_btc_usdt(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_basics`.swap_mark_k_btc_usdt"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def query_swap_mark_k_btm_usdt(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_basics`.swap_mark_k_btm_usdt"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def query_swap_mark_k_bzz_usdt(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_basics`.swap_mark_k_bzz_usdt"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def query_swap_mark_k_cake_usdt(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_basics`.swap_mark_k_cake_usdt"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def query_swap_mark_k_celo_usdt(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_basics`.swap_mark_k_celo_usdt"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def query_swap_mark_k_cfx_usdt(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_basics`.swap_mark_k_cfx_usdt"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def query_swap_mark_k_chz_usdt(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_basics`.swap_mark_k_chz_usdt"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def query_swap_mark_k_comp_usdt(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_basics`.swap_mark_k_comp_usdt"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def query_swap_mark_k_conv_usdt(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_basics`.swap_mark_k_conv_usdt"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def query_swap_mark_k_core_usdt(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_basics`.swap_mark_k_core_usdt"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def query_swap_mark_k_cqt_usdt(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_basics`.swap_mark_k_cqt_usdt"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def query_swap_mark_k_cro_usdt(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_basics`.swap_mark_k_cro_usdt"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def query_swap_mark_k_crv_usdt(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_basics`.swap_mark_k_crv_usdt"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def query_swap_mark_k_cspr_usdt(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_basics`.swap_mark_k_cspr_usdt"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def query_swap_mark_k_cvc_usdt(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_basics`.swap_mark_k_cvc_usdt"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def query_swap_mark_k_dash_usdt(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_basics`.swap_mark_k_dash_usdt"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def query_swap_mark_k_doge_usdt(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_basics`.swap_mark_k_doge_usdt"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def query_swap_mark_k_dot_usdt(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_basics`.swap_mark_k_dot_usdt"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def query_swap_mark_k_dydx_usdt(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_basics`.swap_mark_k_dydx_usdt"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def query_swap_mark_k_efi_usdt(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_basics`.swap_mark_k_efi_usdt"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def query_swap_mark_k_egld_usdt(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_basics`.swap_mark_k_egld_usdt"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def query_swap_mark_k_elon_usdt(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_basics`.swap_mark_k_elon_usdt"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def query_swap_mark_k_enj_usdt(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_basics`.swap_mark_k_enj_usdt"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def query_swap_mark_k_ens_usdt(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_basics`.swap_mark_k_ens_usdt"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def query_swap_mark_k_eos_usdt(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_basics`.swap_mark_k_eos_usdt"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def query_swap_mark_k_etc_usdt(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_basics`.swap_mark_k_etc_usdt"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def query_swap_mark_k_eth_usdt(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_basics`.swap_mark_k_eth_usdt"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def query_swap_mark_k_ethw_usdt(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_basics`.swap_mark_k_ethw_usdt"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def query_swap_mark_k_fil_usdt(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_basics`.swap_mark_k_fil_usdt"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def query_swap_mark_k_flm_usdt(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_basics`.swap_mark_k_flm_usdt"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def query_swap_mark_k_ftm_usdt(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_basics`.swap_mark_k_ftm_usdt"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def query_swap_mark_k_gala_usdt(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_basics`.swap_mark_k_gala_usdt"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def query_swap_mark_k_gods_usdt(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_basics`.swap_mark_k_gods_usdt"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def query_swap_mark_k_grt_usdt(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_basics`.swap_mark_k_grt_usdt"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def query_swap_mark_k_icp_usdt(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_basics`.swap_mark_k_icp_usdt"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def query_swap_mark_k_imx_usdt(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_basics`.swap_mark_k_imx_usdt"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def query_swap_mark_k_iost_usdt(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_basics`.swap_mark_k_iost_usdt"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def query_swap_mark_k_iota_usdt(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_basics`.swap_mark_k_iota_usdt"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def query_swap_mark_k_jst_usdt(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_basics`.swap_mark_k_jst_usdt"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def query_swap_mark_k_kishu_usdt(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_basics`.swap_mark_k_kishu_usdt"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def query_swap_mark_k_knc_usdt(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_basics`.swap_mark_k_knc_usdt"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def query_swap_mark_k_ksm_usdt(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_basics`.swap_mark_k_ksm_usdt"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def query_swap_mark_k_lat_usdt(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_basics`.swap_mark_k_lat_usdt"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def query_swap_mark_k_link_usdt(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_basics`.swap_mark_k_link_usdt"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def query_swap_mark_k_lon_usdt(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_basics`.swap_mark_k_lon_usdt"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def query_swap_mark_k_lpt_usdt(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_basics`.swap_mark_k_lpt_usdt"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def query_swap_mark_k_lrc_usdt(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_basics`.swap_mark_k_lrc_usdt"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def query_swap_mark_k_ltc_usdt(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_basics`.swap_mark_k_ltc_usdt"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def query_swap_mark_k_luna_usdt(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_basics`.swap_mark_k_luna_usdt"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def query_swap_mark_k_mana_usdt(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_basics`.swap_mark_k_mana_usdt"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def query_swap_mark_k_mask_usdt(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_basics`.swap_mark_k_mask_usdt"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def query_swap_mark_k_matic_usdt(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_basics`.swap_mark_k_matic_usdt"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def query_swap_mark_k_mina_usdt(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_basics`.swap_mark_k_mina_usdt"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def query_swap_mark_k_mir_usdt(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_basics`.swap_mark_k_mir_usdt"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def query_swap_mark_k_mkr_usdt(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_basics`.swap_mark_k_mkr_usdt"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def query_swap_mark_k_near_usdt(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_basics`.swap_mark_k_near_usdt"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def query_swap_mark_k_neo_usdt(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_basics`.swap_mark_k_neo_usdt"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def query_swap_mark_k_nft_usdt(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_basics`.swap_mark_k_nft_usdt"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def query_swap_mark_k_omg_usdt(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_basics`.swap_mark_k_omg_usdt"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def query_swap_mark_k_ont_usdt(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_basics`.swap_mark_k_ont_usdt"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def query_swap_mark_k_ordi_usdt(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_basics`.swap_mark_k_ordi_usdt"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def query_swap_mark_k_people_usdt(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_basics`.swap_mark_k_people_usdt"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def query_swap_mark_k_pepe_usdt(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_basics`.swap_mark_k_pepe_usdt"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def query_swap_mark_k_perp_usdt(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_basics`.swap_mark_k_perp_usdt"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def query_swap_mark_k_qtum_usdt(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_basics`.swap_mark_k_qtum_usdt"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def query_swap_mark_k_ren_usdt(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_basics`.swap_mark_k_ren_usdt"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def query_swap_mark_k_rsr_usdt(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_basics`.swap_mark_k_rsr_usdt"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def query_swap_mark_k_rvn_usdt(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_basics`.swap_mark_k_rvn_usdt"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def query_swap_mark_k_sand_usdt(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_basics`.swap_mark_k_sand_usdt"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def query_swap_mark_k_sc_usdt(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_basics`.swap_mark_k_sc_usdt"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def query_swap_mark_k_shib_usdt(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_basics`.swap_mark_k_shib_usdt"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def query_swap_mark_k_slp_usdt(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_basics`.swap_mark_k_slp_usdt"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def query_swap_mark_k_snx_usdt(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_basics`.swap_mark_k_snx_usdt"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def query_swap_mark_k_sol_usdt(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_basics`.swap_mark_k_sol_usdt"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def query_swap_mark_k_srm_usdt(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_basics`.swap_mark_k_srm_usdt"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def query_swap_mark_k_starl_usdt(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_basics`.swap_mark_k_starl_usdt"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def query_swap_mark_k_storj_usdt(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_basics`.swap_mark_k_storj_usdt"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def query_swap_mark_k_sun_usdt(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_basics`.swap_mark_k_sun_usdt"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def query_swap_mark_k_sushi_usdt(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_basics`.swap_mark_k_sushi_usdt"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def query_swap_mark_k_swrv_usdt(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_basics`.swap_mark_k_swrv_usdt"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def query_swap_mark_k_theta_usdt(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_basics`.swap_mark_k_theta_usdt"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def query_swap_mark_k_toncoin_usdt(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_basics`.swap_mark_k_toncoin_usdt"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def query_swap_mark_k_torn_usdt(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_basics`.swap_mark_k_torn_usdt"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def query_swap_mark_k_trb_usdt(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_basics`.swap_mark_k_trb_usdt"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def query_swap_mark_k_trx_usdt(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_basics`.swap_mark_k_trx_usdt"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def query_swap_mark_k_uma_usdt(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_basics`.swap_mark_k_uma_usdt"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def query_swap_mark_k_uni_usdt(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_basics`.swap_mark_k_uni_usdt"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def query_swap_mark_k_waves_usdt(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_basics`.swap_mark_k_waves_usdt"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def query_swap_mark_k_wncg_usdt(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_basics`.swap_mark_k_wncg_usdt"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def query_swap_mark_k_wnxm_usdt(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_basics`.swap_mark_k_wnxm_usdt"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def query_swap_mark_k_xch_usdt(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_basics`.swap_mark_k_xch_usdt"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def query_swap_mark_k_xem_usdt(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_basics`.swap_mark_k_xem_usdt"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def query_swap_mark_k_xlm_usdt(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_basics`.swap_mark_k_xlm_usdt"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def query_swap_mark_k_xmr_usdt(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_basics`.swap_mark_k_xmr_usdt"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def query_swap_mark_k_xrp_usdt(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_basics`.swap_mark_k_xrp_usdt"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def query_swap_mark_k_xtz_usdt(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_basics`.swap_mark_k_xtz_usdt"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def query_swap_mark_k_yfi_usdt(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_basics`.swap_mark_k_yfi_usdt"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def query_swap_mark_k_yfii_usdt(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_basics`.swap_mark_k_yfii_usdt"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def query_swap_mark_k_ygg_usdt(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_basics`.swap_mark_k_ygg_usdt"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def query_swap_mark_k_zec_usdt(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_basics`.swap_mark_k_zec_usdt"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def query_swap_mark_k_zen_usdt(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_basics`.swap_mark_k_zen_usdt"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def query_swap_mark_k_zil_usdt(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_basics`.swap_mark_k_zil_usdt"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def query_swap_mark_k_zrx_usdt(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_basics`.swap_mark_k_zrx_usdt"
		return sql


class SuperexBasicsCustom:
	"""
	@ 自定义数据库查询方法
	@ 类方法由测试人员定义
	"""

	@staticmethod
	@SqlTools.custom_sql
	def filter_tb_name():
		pass


if __name__ == '__main__':
	test_base = SuperexBasicsBase()
	test_custom = SuperexBasicsCustom()
