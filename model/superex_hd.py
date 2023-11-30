# !/usr/bin/env python
# -*- coding: utf-8 -*-
from utils.database.mysql_control import SqlTools


class SuperexHdBase:
	"""
	@ 基础数据库查询方法
	@ 此类方法由脚本[generate_model_file.py]生成，不允许新增或者修改
	@ 此类方法由脚本[generate_model_file.py]生成，不允许新增或者修改
	@ 此类方法由脚本[generate_model_file.py]生成，不允许新增或者修改
	"""

	@staticmethod
	@SqlTools.table_custom_condition
	def query_avalanchec_address(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_hd`.avalanchec_address"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def query_avalanchec_address_transaction(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_hd`.avalanchec_address_transaction"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def query_avalanchec_balance(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_hd`.avalanchec_balance"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def query_avalanchec_token(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_hd`.avalanchec_token"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def query_avalanchec_transaction(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_hd`.avalanchec_transaction"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def query_bitcoin_btc_address(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_hd`.bitcoin_btc_address"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def query_bitcoin_btc_asset(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_hd`.bitcoin_btc_asset"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def query_bitcoin_btc_branch(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_hd`.bitcoin_btc_branch"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def query_bitcoin_btc_transaction(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_hd`.bitcoin_btc_transaction"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def query_bitcoin_btc_transaction_details(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_hd`.bitcoin_btc_transaction_details"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def query_bsc_address(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_hd`.bsc_address"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def query_bsc_address_transaction(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_hd`.bsc_address_transaction"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def query_bsc_balance(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_hd`.bsc_balance"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def query_bsc_token(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_hd`.bsc_token"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def query_bsc_transaction(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_hd`.bsc_transaction"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def query_btc_series_symbol(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_hd`.btc_series_symbol"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def query_chain_config(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_hd`.chain_config"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def query_dappradar_category(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_hd`.dappradar_category"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def query_dappradar_chain(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_hd`.dappradar_chain"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def query_dappradar_chain_category_desc(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_hd`.dappradar_chain_category_desc"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def query_dappradar_chain_desc_topn(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_hd`.dappradar_chain_desc_topn"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def query_dappradar_desc_language(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_hd`.dappradar_desc_language"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def query_dappradar_description(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_hd`.dappradar_description"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def query_doge_balance(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_hd`.doge_balance"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def query_doge_transaction(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_hd`.doge_transaction"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def query_doge_transaction_details(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_hd`.doge_transaction_details"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def query_eth_address(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_hd`.eth_address"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def query_eth_address_transaction(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_hd`.eth_address_transaction"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def query_eth_balance(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_hd`.eth_balance"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def query_eth_token(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_hd`.eth_token"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def query_eth_transaction(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_hd`.eth_transaction"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def query_omni_address_transaction(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_hd`.omni_address_transaction"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def query_omni_transaction(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_hd`.omni_transaction"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def query_polygon_address(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_hd`.polygon_address"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def query_polygon_address_transaction(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_hd`.polygon_address_transaction"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def query_polygon_balance(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_hd`.polygon_balance"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def query_polygon_token(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_hd`.polygon_token"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def query_polygon_transaction(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_hd`.polygon_transaction"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def query_scs_address(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_hd`.scs_address"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def query_scs_address_transaction(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_hd`.scs_address_transaction"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def query_scs_balance(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_hd`.scs_balance"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def query_scs_token(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_hd`.scs_token"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def query_scs_transaction(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_hd`.scs_transaction"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def query_tron_address(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_hd`.tron_address"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def query_tron_asset(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_hd`.tron_asset"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def query_tron_token(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_hd`.tron_token"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def query_tron_token_nile(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_hd`.tron_token_nile"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def query_tron_transaction(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_hd`.tron_transaction"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def query_tscs_address(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_hd`.tscs_address"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def query_tscs_address_transaction(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_hd`.tscs_address_transaction"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def query_tscs_balance(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_hd`.tscs_balance"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def query_tscs_token(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_hd`.tscs_token"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def query_tscs_transaction(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_hd`.tscs_transaction"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def query_web3j_address(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_hd`.web3j_address"
		return sql


class SuperexHdCustom:
	"""
	@ 自定义数据库查询方法
	@ 类方法由测试人员定义
	"""

	@staticmethod
	@SqlTools.custom_sql
	def filter_tb_name():
		pass


if __name__ == '__main__':
	test_base = SuperexHdBase()
	test_custom = SuperexHdCustom()
