# _*_ coding: utf-8 _*_
# Time:     2023/10/8 14:47
# Author:   Otter.Lin
# Describe:
from decimal import Decimal

from utils.database.mysql_control import MysqlDB


class ModelBrokerRebate:
    def __init__(self):
        self._db = MysqlDB()

    def get_user_assets(self, user_id, user_type, trade_type, currency):
        """
        :param user_id:
        :param user_type:
        :param trade_type:
        :param currency:
        :return:
        """
        sql = (f"select * from `superex_broker`.user_assets where user_id={user_id} and"
               f" user_type = {user_type} and trade_type = {trade_type} and currency = '{currency}'")
        return self._db.query(sql)

    def get_user_assets_symbol(self, symbol: str, user_id, user_type, trade_type) -> dict:
        """
        获取用户各个币种的资产，如果有没产生币种的资产则为 0
        :param symbol:
        :param user_id:
        :param user_type:
        :param trade_type:
        :return:
        """
        # 可能涉及的资产
        symbol_list = symbol.split('_')
        # 这里添加列表后可能会出现重复的，后面返回的时候是字典类型会自动去重
        symbol_list.append('et')
        account_list = dict()
        for symbol in symbol_list:
            result = self.get_user_assets(user_id, user_type, trade_type, symbol)
            _t = dict()
            if len(result) == 0:
                # 如果没有被更新的数据，则表示用户当前没有该币种，则填充 0 的数据
                _t['pending'] = Decimal('0.00')
                _t['settled'] = Decimal('0.00')
                _t['withdrawal'] = Decimal('0.00')
                _t['total'] = Decimal('0.00')
            elif len(result) == 1:
                _t['pending'] = result[0]['pending']
                _t['settled'] = result[0]['settled']
                _t['withdrawal'] = result[0]['withdrawal']
                _t['total'] = result[0]['total']
            else:
                raise ValueError('存在重复的数据')
            account_list[symbol] = _t

        return account_list

    def get_normal_user_assets(self, user_id, user_type, trade_type, currency):
        """
        :param user_id:
        :param user_type:
        :param trade_type:
        :param currency:
        :return:
        """
        sql = (f"select * from `superex_broker`.normal_user_assets where user_id={user_id} and"
               f" user_type = {user_type} and trade_type = {trade_type} and currency = '{currency}'")
        return self._db.query(sql)

    def get_normal_user_assets_symbol(self, symbol: str, user_id, user_type, trade_type) -> dict:
        """
        获取用户各个币种的资产，如果有没产生币种的资产则为 0
        :param symbol:
        :param user_id:
        :param user_type:
        :param trade_type:
        :return:
        """
        # 可能涉及的资产
        symbol_list = symbol.split('_')
        # 这里添加列表后可能会出现重复的，后面返回的时候是字典类型会自动去重
        symbol_list.append('et')
        account_list = dict()
        for symbol in symbol_list:
            result = self.get_normal_user_assets(user_id, user_type, trade_type, symbol)
            _t = dict()
            if len(result) == 0:
                # 如果没有被更新的数据，则表示用户当前没有该币种，则填充 0 的数据
                _t['pending'] = Decimal(0.00)
                _t['settled'] = Decimal(0.00)
                _t['withdrawal'] = Decimal(0.00)
                _t['total'] = Decimal(0.00)
            elif len(result) == 1:
                _t['pending'] = result[0]['pending']
                _t['settled'] = result[0]['settled']
                _t['withdrawal'] = result[0]['withdrawal']
                _t['total'] = result[0]['total']
            else:
                raise ValueError('存在重复的数据')
            account_list[symbol] = _t

        return account_list

    def assert_normal_user_assets(self):
        sql = f""
if __name__ == '__main__':
    t = ModelBrokerRebate()
    f = t.get_user_assets(user_id=1001)
    print(f)
