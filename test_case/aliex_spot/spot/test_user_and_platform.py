# _*_ coding: utf-8 _*_
# Time:     2024/2/21 16:25
# Author:   Otter.Lin
# Describe:
from model.superex_trade import SuperexTrade
from utils.context_function.calculate import Calculate
from decimal import Decimal
from utils.database.mysql_control import MysqlDB
from utils.database.impala import Impala


class TestUserAndPlatform:
    coin_list = dict()

    def test(self):
        db = MysqlDB()

        sql = 'select currency,sum((available+frozen)) as total from superex_trade.spot_user_assets group by currency'
        _list = db.query(sql)
        self.add(_list)

        sql = 'select currency,sum((available+frozen)) as total from superex_trade.swap_front_user_assets group by currency'
        _list = db.query(sql)
        self.add(_list)

        sql = 'select currency,sum((available+frozen+assure)) as total from superex_trade.otc_user_assets group by currency'
        _list = db.query(sql)
        self.add(_list)

        sql = 'select currency,sum((balance+flexible_balance+frozen_balance)) as total from superex_finance.account group by currency'
        _list = db.query(sql)
        self.add(_list)

        sql = 'select currency,sum(amount) as total from superex_finance.deposit where state in (1,2) group by currency'
        _list = db.query(sql)
        self.add(_list)

        print(self.coin_list)

    def test_im(self):
        db = Impala('ods')

        sql = 'select currency,sum((available+frozen)) as total from ods_superex_trade_spot_user_assets group by currency'
        _list = db.query(sql)
        self.add(_list)

        sql = 'select currency,sum((available+frozen)) as total from ods_superex_trade_swap_front_user_assets group by currency'
        _list = db.query(sql)
        self.add(_list)

        sql = 'select currency,sum((available+frozen+cash_deposit)) as total from ods_superex_otc_otc_user_assets group by currency'
        _list = db.query(sql)
        self.add(_list)

        sql = 'select currency,sum((balance+flexible_balance+frozen_balance)) as total from ods_superex_finance_account group by currency'
        _list = db.query(sql)
        self.add(_list)

        sql = 'select currency,sum(amount) as total from ods_superex_finance_deposit where state in (1,2) group by currency'
        _list = db.query(sql)
        self.add(_list)

        print(self.coin_list)
        print(self.coin_list['usdt'])

    def add(self, _list):
        for item in _list:
            currency = item['currency']
            total = item['total']
            if not TestUserAndPlatform.coin_list.__contains__(str(currency)):
                TestUserAndPlatform.coin_list[currency] = dict()
                TestUserAndPlatform.coin_list[currency]['amount'] = Decimal('0.0')
            TestUserAndPlatform.coin_list[currency]['amount'] = self.coin_list[currency]['amount'] + total

    # 101066535468.9889073797382865
    # 101066539243.9889073797382865
    # 101066535458.98890737
