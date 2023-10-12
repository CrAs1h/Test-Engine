# _*_ coding: utf-8 _*_
# Time:     2023/10/8 14:47
# Author:   Otter.Lin
# Describe:
from decimal import Decimal
from time import sleep

from pymysql.err import IntegrityError

from utils.database.mysql_control import MysqlDB


class ModelBrokerWithDrawInit:
    def __init__(self):
        self._db = MysqlDB()
        self.user_type = [1, 2]
        # '1:合约 2:现货'
        self.trade_type = [1, 2]
        self.currency = ['et', 'usdt', 'eth', 'btc']

    def normal_user_assets(self, user_id, user_type, trade_type, currency, pending, settled, withdrawal, total):
        """
        :param user_id:
        :param user_type:
        :param trade_type:
        :param currency:
        :param pending:
        :param settled:
        :param withdrawal:
        :param total:
        :return:
        """
        sql = (f"UPDATE `superex_broker`.`normal_user_assets` "
               f"SET user_type = {user_type},trade_type={trade_type},currency={currency},`pending` ={pending}, "
               f"`settled` ='{settled}' , `withdrawal` ={withdrawal},`total` = {total} WHERE `user_id` = {user_id}")
        self._db.execute(sql)

    def user_assets(self, user_id, user_type, trade_type, currency, pending, settled, withdrawal, total):
        """
        :param user_id:
        :param user_type:
        :param trade_type:
        :param currency:
        :param pending:
        :param settled:
        :param withdrawal:
        :param total:
        :return:
        """
        sql = (f"UPDATE `superex_broker`.`user_assets` "
               f"SET user_type = {user_type},trade_type={trade_type},currency='{currency}',`pending` ={pending}, "
               f"`settled` ='{settled}' , `withdrawal` ={withdrawal},`total` = {total} "
               f"WHERE `user_id` = {user_id} and user_type = {user_type} and trade_type={trade_type} and "
               f"currency='{currency}'")
        return self._db.execute(sql)

    def get_user_assets(self,symbol:str, user_id, user_type, trade_type, currency, pending, settled, withdrawal, total):
        """
        获取用户各个币种的资产，如果有没产生币种的资产则为 0
        :param symbol:
        :param user_id:
        :param user_type:
        :param trade_type:
        :param currency:
        :param pending:
        :param settled:
        :param withdrawal:
        :param total:
        :return:
        """
        # 可能涉及的资产
        symbol_list = symbol.split('_').append('et')

        for symbol in symbol_list:
            self.user_assets()

    def init_normal_user_assets(self, user_id, settled: str = "0.00"):
        """
        重置常规账户的资产
        :param user_id:
        :param settled:
        :return:
        """
        sql = (f"UPDATE `superex_broker`.`normal_user_assets` "
               f"SET `pending` ='0.00', `settled` ='{settled}' , `withdrawal` ='0.00',"
               f" `total` = '0.00' WHERE `user_id` = {user_id}")
        self._db.execute(sql)
        sleep(2)
        for _ut in self.user_type:
            for _tt in self.trade_type:
                for _c in self.currency:
                    # 如果是合约则只有USDT
                    if _tt == 1:
                        _c = 'usdt'
                    insert_sql = (
                        f"INSERT INTO `superex_broker`.`normal_user_assets` (`user_type`, `trade_type`, `user_id`, "
                        f"`currency`, `pending`, `settled`, `withdrawal`, `total`) "
                        f"VALUES ({_ut}, {_tt}, {user_id}, '{_c}', '0.00','{settled}', '0.00', '0.00')")
                    self.user_assets_insert(insert_sql)

    def init_user_assets(self, user_id, settled: str = "0.00"):
        """
        重置代理商账户的资产
        :param user_id:
        :param settled:
        :return:
        """
        sql = (f"UPDATE `superex_broker`.`user_assets` "
               f"SET `pending` ={Decimal(0.00)}, `settled` ={settled} , `withdrawal` ={Decimal(0.00)},"
               f" `total` = {Decimal(0.00)} WHERE `user_id` = {user_id}")
        self._db.execute(sql)
        sleep(2)
        for _ut in self.user_type:
            for _tt in self.trade_type:
                for _c in self.currency:
                    # 如果是合约则只有USDT
                    if _tt == 1:
                        _c = 'usdt'
                    insert_sql = (
                        f"INSERT INTO `superex_broker`.`user_assets` (`user_type`, `trade_type`, `user_id`, "
                        f"`currency`, `pending`, `settled`, `withdrawal`, `total`) "
                        f"VALUES ({_ut}, {_tt}, {user_id}, '{_c}', '0.00','{settled}', '0.00', '0.00')")
                    self.user_assets_insert(insert_sql)

    def user_assets_insert(self, sql):
        """
        再次封装，让重复的主键不要报错，继续执行
        :param sql:
        :return:
        """
        try:
            self._db.execute(sql)
        except IntegrityError:
            pass


class ModelBrokerWithDraw:
    def __init__(self):
        self._db = MysqlDB()

    def assert_user_assets(self, user_id, user_type, trade_type, currency, pending, settled, withdrawal, total) -> bool:
        """
        :param user_id:
        :param user_type:
        :param trade_type:
        :param currency:
        :param pending:
        :param settled:
        :param withdrawal:
        :param total:
        :return:
        """
        sql = (f"select * from `superex_broker`.user_assets "
               f"where user_id = {user_id} and user_type={user_type} and trade_type= {trade_type} "
               f"and currency='{currency}' and pending={pending} and settled={settled} "
               f"and withdrawal ={withdrawal} and total={total}")
        result = self._db.query(sql)
        if len(result) == 1:
            return True
        else:
            return False

    def assert_normal_user_assets(self, user_id, user_type, trade_type, currency, pending, settled, withdrawal, total):
        """
        :param user_id:
        :param user_type:
        :param trade_type:
        :param currency:
        :param pending:
        :param settled:
        :param withdrawal:
        :param total:
        :return:
        """
        sql = (f"select * from `superex_broker`.normal_user_assets "
               f"where user_id = {user_id} and user_type={user_type} and trade_type= {trade_type} "
               f"and currency='{currency}' and pending={pending} and settled={settled} "
               f"and withdrawal ={withdrawal} and total={total}")
        result = self._db.query(sql)
        if len(result) == 1:
            return True
        else:
            return False

    def assert_user_money_log(self, user_id, currency, money, trade_type, user_type, money_type):
        """
        :param user_id:
        :param currency:
        :param money:
        :param trade_type:
        :param user_type:
        :param money_type:
        :return:
        """
        sql = (f"select * from `superex_broker`.user_money_log where user_id ={user_id} and currency ='{currency}' "
               f"and money = {money} and trade_type = {trade_type} and user_type={user_type} "
               f"and money_type={money_type} ")
        result = self._db.query(sql)
        if len(result) == 1:
            return True
        else:
            return False


if __name__ == '__main__':
    t = ModelBrokerWithDrawInit()
    # t.init_normal_user_assets('20220958', '2.00')
    # t.init_user_assets('20220958', '2.00')
    a = t.get_user_assets('usdt_btc','20220958',1,2,'usdt','0.0','0.0','0.0','0.0')
    print(a)