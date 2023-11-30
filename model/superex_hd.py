# !/usr/bin/env python
# -*- coding: utf-8 -*-
from utils.database.mysql_control import SqlTools


class SuperexHd:
	"""
	@ 基础数据库查询方法
	@ 此类方法由脚本[generate_model_file.py]生成，不允许新增或者修改
	@ 此类方法由脚本[generate_model_file.py]生成，不允许新增或者修改
	@ 此类方法由脚本[generate_model_file.py]生成，不允许新增或者修改
	"""

	@staticmethod
	@SqlTools.table_custom_condition
	def avalanchec_address(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_hd`.avalanchec_address"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def avalanchec_address_transaction(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_hd`.avalanchec_address_transaction"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def avalanchec_balance(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_hd`.avalanchec_balance"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def avalanchec_token(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_hd`.avalanchec_token"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def avalanchec_transaction(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_hd`.avalanchec_transaction"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def bitcoin_btc_address(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_hd`.bitcoin_btc_address"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def bitcoin_btc_asset(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_hd`.bitcoin_btc_asset"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def bitcoin_btc_branch(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_hd`.bitcoin_btc_branch"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def bitcoin_btc_transaction(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_hd`.bitcoin_btc_transaction"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def bitcoin_btc_transaction_details(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_hd`.bitcoin_btc_transaction_details"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def bsc_address(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_hd`.bsc_address"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def bsc_address_transaction(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_hd`.bsc_address_transaction"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def bsc_balance(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_hd`.bsc_balance"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def bsc_token(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_hd`.bsc_token"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def bsc_transaction(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_hd`.bsc_transaction"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def btc_series_symbol(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_hd`.btc_series_symbol"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def chain_config(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_hd`.chain_config"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def dappradar_category(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_hd`.dappradar_category"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def dappradar_chain(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_hd`.dappradar_chain"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def dappradar_chain_category_desc(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_hd`.dappradar_chain_category_desc"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def dappradar_chain_desc_topn(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_hd`.dappradar_chain_desc_topn"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def dappradar_desc_language(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_hd`.dappradar_desc_language"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def dappradar_description(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_hd`.dappradar_description"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def doge_balance(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_hd`.doge_balance"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def doge_transaction(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_hd`.doge_transaction"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def doge_transaction_details(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_hd`.doge_transaction_details"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def eth_address(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_hd`.eth_address"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def eth_address_transaction(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_hd`.eth_address_transaction"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def eth_balance(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_hd`.eth_balance"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def eth_token(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_hd`.eth_token"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def eth_transaction(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_hd`.eth_transaction"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def omni_address_transaction(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_hd`.omni_address_transaction"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def omni_transaction(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_hd`.omni_transaction"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def polygon_address(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_hd`.polygon_address"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def polygon_address_transaction(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_hd`.polygon_address_transaction"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def polygon_balance(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_hd`.polygon_balance"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def polygon_token(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_hd`.polygon_token"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def polygon_transaction(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_hd`.polygon_transaction"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def scs_address(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_hd`.scs_address"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def scs_address_transaction(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_hd`.scs_address_transaction"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def scs_balance(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_hd`.scs_balance"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def scs_token(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_hd`.scs_token"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def scs_transaction(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_hd`.scs_transaction"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def tron_address(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_hd`.tron_address"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def tron_asset(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_hd`.tron_asset"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def tron_token(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_hd`.tron_token"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def tron_token_nile(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_hd`.tron_token_nile"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def tron_transaction(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_hd`.tron_transaction"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def tscs_address(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_hd`.tscs_address"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def tscs_address_transaction(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_hd`.tscs_address_transaction"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def tscs_balance(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_hd`.tscs_balance"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def tscs_token(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_hd`.tscs_token"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def tscs_transaction(*args, **kwargs):
		"""
		:return:
		"""
		sql = "select * from `superex_hd`.tscs_transaction"
		return sql

	@staticmethod
	@SqlTools.table_custom_condition
	def web3j_address(*args, **kwargs):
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
	test_base = SuperexHd()
	test_custom = SuperexHdCustom()
