# _*_ coding: utf-8 _*_
# Time:     2023/10/8 14:47
# Author:   Otter.Lin
# Describe:
from functools import wraps
from decimal import Decimal

from utils.database.mysql_control import MysqlDB


class ModelBroker:
    def __init__(self):
        self._db = MysqlDB()

    def get_user_assets(self, user_id, user_type: int = 1, trade_type: int = None) -> list:
        """
        :param user_id:
        :param user_type: 1:代理商 2:代理商下级用户
        :param trade_type:  1:合约 2:现货
        :return:
        """
        if trade_type:
            sql = (f"select * from `superex_broker`.user_assets "
                   f"where trade_type = {trade_type} and user_type = {user_type} and user_id = {user_id}")
        else:
            sql = (f"select * from `superex_broker`.user_assets "
                   f"where user_type = {user_type} and user_id = {user_id}")
        return self._db.query(sql)

    def get_normal_user_assets(self, user_id, user_type: int = 1, trade_type: int = None) -> list:
        """
        :param user_id:
        :param user_type: 1:上级用户 2:下级用户
        :param trade_type:  1:合约 2:现货
        :return:
        """
        if trade_type:
            sql = (f"select * from `superex_broker`.normal_user_assets "
                   f"where trade_type = {trade_type} and user_type = {user_type} and user_id = {user_id}")
        else:
            sql = (f"select * from `superex_broker`.normal_user_assets "
                   f"where user_type = {user_type} and user_id = {user_id}")
        return self._db.query(sql)

    def get_user_assets_all(self, trade_type: int = 1) -> list:
        """
        trade_type:  1:合约 2:现货
        :return:
        """
        sql = (f"select currency,sum(pending) as 'pending' ,sum(settled) as 'settled',sum(withdrawal) as 'withdrawal' "
               f"from `superex_broker`.user_assets where trade_type = {trade_type} group by currency")
        return self._db.query(sql)

    def get_user_money_log(self, trade_type: int, money_type: tuple):
        """
        资金记录统计用
        :param trade_type:  1 合约  2 现货
        :param money_type:  类型：1.增加预估佣金 2.预估到余额 3.提现 4.提现失败 5.冲正  6.手动添加 7.手动扣减'
        :return:
        """
        sql = (f"select * from `superex_broker`.user_money_log where trade_type ={trade_type} "
               f"and money_type in {money_type}")
        return self._db.query(sql)

    def get_user_invitation_record(self, user_id):
        """
        通过上级id 查询所有邀请记录
        :param user_id:
        :return:
        """
        sql = f"select * from `superex_broker`.user_invitation_record where user_id ={user_id} "
        return self._db.query(sql)

    def get_user_invitation_record_invitee(self, invitee_id):
        """
        通过下级ID查看上级用户
        :param invitee_id:
        :return:
        """
        sql = f"select * from `superex_broker`.user_invitation_record where invitee_id ={invitee_id} "
        return self._db.query(sql)

    def get_user_invitation_id(self, invitation_id):
        """
        通过邀请码ID 获取信息
        :param invitation_id:
        :return:
        """
        sql = f"select * from `superex_broker`.user_invitation where id = {invitation_id}"
        return self._db.query(sql)

    def get_normal_invitation(self, user_id):
        """
        :param user_id:
        :return:
        """
        sql = f"select * from `superex_broker`.user_invitation where user_id = {user_id} and is_default=1"
        return self._db.query(sql)

    def get_broker(self, user_id):
        sql = f"select * from `superex_broker`.broker where id = {user_id}"
        return self._db.query(sql)

    def get_user_invitation_profit(self, upper_user_id, lower_user_id, trade_type):
        sql = (f"select * from `superex_broker`.user_invitation_profit "
               f"where inviter_id={upper_user_id} and invitee_id={lower_user_id} and type={trade_type}")
        result = self._db.query(sql)
        if len(result) == 1:
            return result[0]['amount']
        elif len(result) == 0:
            return Decimal('0.0')
        else:
            raise ValueError('存在多条返佣累计记录')


class Tools:
    @staticmethod
    def custom_data(func):
        @wraps(func)
        def transfer(*args, **kwargs):
            data = func(*args, **kwargs)
            report_data = dict()
            if len(data) == 0:
                report_data['rebate'] = Decimal('0.0')
                report_data['fee'] = Decimal('0.0')
                report_data['deal_amount'] = Decimal('0.0')
                report_data['count'] = 0
            elif len(data) == 1:
                report_data['rebate'] = data[0]['rebate']
                report_data['fee'] = data[0]['fee']
                report_data['deal_amount'] = data[0]['deal_amount']
                try:
                    report_data['count'] = data[0]['spot_count']
                except KeyError:
                    report_data['count'] = data[0]['swap_count']
            else:
                raise ValueError('查询结果存在多条数据')
            return report_data

        return transfer


class BrokerReport:
    def __init__(self):
        self._db = MysqlDB()

    @Tools.custom_data
    def get_swap_reports_broker_day(self, invitation_id, broker_id, day_time) -> list:
        sql = f"select * from `superex_broker`.swap_reports_broker_day " \
              f"where invitation_id =  {invitation_id} and broker_id = {broker_id} and day_time='{day_time}'"
        return self._db.query(sql)

    @Tools.custom_data
    def get_swap_reports_broker_all(self, invitation_id, broker_id) -> list:
        sql = f"select * from `superex_broker`.swap_reports_broker_all " \
              f"where invitation_id =  {invitation_id} and broker_id = {broker_id}"
        return self._db.query(sql)

    @Tools.custom_data
    def get_swap_reports_user_day(self, invitation_id, user_id, day_time) -> list:
        sql = (f"select * from `superex_broker`.swap_reports_user_day where invitation_id =  {invitation_id} "
               f"and user_id = {user_id} and day_time='{day_time}'")
        return self._db.query(sql)

    @Tools.custom_data
    def get_swap_reports_user_all(self, invitation_id, user_id) -> list:
        sql = (f"select * from `superex_broker`.swap_reports_user_all where invitation_id =  {invitation_id} and "
               f"user_id = {user_id}")
        return self._db.query(sql)

    @Tools.custom_data
    def get_spot_reports_broker_day(self, invitation_id, broker_id, day_time) -> list:
        sql = (f"select * from `superex_broker`.spot_reports_broker_day where invitation_id =  {invitation_id} "
               f"and broker_id = {broker_id} and day_time='{day_time}'")
        return self._db.query(sql)

    @Tools.custom_data
    def get_spot_reports_broker_all(self, invitation_id, broker_id) -> list:
        sql = (f"select * from `superex_broker`.spot_reports_broker_all where invitation_id =  {invitation_id} "
               f"and broker_id = {broker_id}")
        return self._db.query(sql)

    @Tools.custom_data
    def get_spot_reports_user_day(self, invitation_id, user_id, day_time) -> list:
        sql = (f"select * from `superex_broker`.spot_reports_user_day where invitation_id =  {invitation_id} "
               f"and user_id = {user_id} and day_time='{day_time}'")
        return self._db.query(sql)

    @Tools.custom_data
    def get_spot_reports_user_all(self, invitation_id, user_id) -> list:
        sql = (f"select * from `superex_broker`.spot_reports_user_all where invitation_id =  {invitation_id} "
               f"and user_id = {user_id}")
        return self._db.query(sql)

    # 常规
    @Tools.custom_data
    def get_normal_swap_reports_inviter_day(self, invitation_id, upper_id, day_time) -> list:
        sql = (f"select * from `superex_broker`.normal_swap_reports_inviter_day where invitation_id =  {invitation_id} "
               f"and user_id = {upper_id} and day_time='{day_time}'")
        return self._db.query(sql)

    @Tools.custom_data
    def get_normal_swap_reports_inviter_all(self, invitation_id, upper_id) -> list:
        sql = (f"select * from `superex_broker`.normal_swap_reports_inviter_all where invitation_id =  {invitation_id} "
               f"and user_id = {upper_id}")
        return self._db.query(sql)

    @Tools.custom_data
    def get_normal_swap_reports_invitee_day(self, invitation_id, user_id, day_time) -> list:
        sql = (f"select * from `superex_broker`.normal_swap_reports_invitee_day where invitation_id =  {invitation_id} "
               f"and user_id = {user_id} and day_time='{day_time}'")
        return self._db.query(sql)

    @Tools.custom_data
    def get_normal_swap_reports_invitee_all(self, invitation_id, user_id):
        sql = f"select * from `superex_broker`.normal_swap_reports_invitee_all " \
              f"where invitation_id =  {invitation_id} and user_id = {user_id}"
        return self._db.query(sql)

    @Tools.custom_data
    def get_normal_spot_reports_inviter_day(self, invitation_id, user_id, day_time) -> list:
        sql = (f"select * from `superex_broker`.normal_spot_reports_inviter_day where invitation_id =  {invitation_id} "
               f"and user_id = {user_id} and day_time='{day_time}'")
        return self._db.query(sql)

    @Tools.custom_data
    def get_normal_spot_reports_inviter_all(self, invitation_id, user_id) -> list:
        sql = (f"select * from `superex_broker`.normal_spot_reports_inviter_all where invitation_id =  {invitation_id} "
               f"and user_id = {user_id}")
        return self._db.query(sql)

    @Tools.custom_data
    def get_normal_spot_reports_invitee_day(self, invitation_id, user_id, day_time) -> list:
        sql = (f"select * from `superex_broker`.normal_spot_reports_invitee_day where invitation_id =  {invitation_id} "
               f"and user_id = {user_id} and day_time='{day_time}'")
        return self._db.query(sql)

    @Tools.custom_data
    def get_normal_spot_reports_invitee_all(self, invitation_id, user_id) -> list:
        sql = (f"select * from `superex_broker`.normal_spot_reports_invitee_all where invitation_id =  {invitation_id} "
               f"and user_id = {user_id}")
        return self._db.query(sql)


if __name__ == '__main__':
    t = BrokerReport()
    a = t.get_normal_swap_reports_invitee_all('18646', '202211044')
    print(a)
