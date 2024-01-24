# _*_ coding: utf-8 _*_
# Time:     2024/1/24 15:27
# Author:   Otter.Lin
# Describe:
from utils.database.mysql_control import MysqlDB
from model.superex_broker import SuperexBroker


class TestBrokerCorrection:
    db = MysqlDB()

    def test_task(self):
        # 删除初始数据
        del_sql = "delete from superex_broker.correction_detail"
        # self.db.execute(del_sql)

        record_list = SuperexBroker.correction(trade_type=1, detail_status=0,)
        for item in record_list:
            _sql = (f"select broker_user_id,sum(broker_price) as b,user_id,sum(user_price) as u "
                    f"from `superex_broker`.swap_record where id in ({item['orderIds']}) GROUP BY broker_user_id,user_id")
            create_time = item['create_time']
            py_list = self.db.query(_sql)
            for one in py_list:
                SuperexBroker.correction_detail(
                    broker_user_id=one['broker_user_id'],
                    broker_money=one['b'],
                    user_id=one['user_id'],
                    user_money=one['u'],
                    correction_time=str(create_time),
                    _assert=True
                )
