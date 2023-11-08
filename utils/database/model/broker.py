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

    def get_normal_user_assets_all(self, trade_type: int = None) -> list:
        sql = f"select * from `superex_broker`.normal_user_assets where trade_type = {trade_type}"
        return self._db.query(sql)

    def get_broker_settle_center_list(self):
        sql = (f"select b.name,b.user_id,u.currency,sum(u.withdrawal) as withdrawal,"
               f"sum(u.settled) as settled,sum(u.pending) as pending,sum(u.total) as total "
               f"from `superex_broker`.broker as b "
               f"LEFT JOIN `superex_broker`.user_assets as u on b.user_id = u.user_id "
               f"where u.trade_type = 2 "
               f"GROUP BY b.name,b.user_id,u.currency")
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
        """
        :param user_id:
        :return:
        """
        sql = f"select * from `superex_broker`.broker where user_id = {user_id}"
        return self._db.query(sql)

    def get_channel_info(self, channel_id):
        """
        :param channel_id:
        :return:
        """
        sql = f"select * from `superex_broker`.channel where id = {channel_id}"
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

    @staticmethod
    def assert_order(func):
        @wraps(func)
        def transfer(*args, **kwargs):
            data = func(*args, **kwargs)
            if len(data) > 0:
                return True
            else:
                return False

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

    @Tools.assert_order
    def assert_normal_swap_record(self, order_id, lower_user_id, symbol, trade_type, deal_amount, trade_volume, profit,
                                  fee, role, fee_currency, status, invitation_id, upper_user_id, upper_profit,
                                  lower_profit, correction_status):
        sql = (f"select * from `superex_broker`.normal_swap_record where order_id={order_id} "
               f"and user_id={lower_user_id} and symbol='{symbol}' and trade_type={trade_type} "
               f"and deal_amount={str(deal_amount)} and trade_volume={str(trade_volume)} and profit={str(profit)} "
               f"and fee={str(fee)} "
               f"and role={role} and fee_currency='{fee_currency}' and status={status} "
               f"and invitation_id={invitation_id} and inviter_id={upper_user_id} and inviter_price={str(upper_profit)} "
               f"and invitee_price={str(lower_profit)} and correction_status={correction_status}")

        return self._db.query(sql)

    @Tools.assert_order
    def assert_normal_swap_reports_detail(self, invitation_id, order_id, upper_user_id, lower_user_id, symbol,
                                          trade_price, trade_volume,
                                          in_amount, deal_amount, fee, inviter_rebate_ratio, inviter_rebate,
                                          invitee_rebate_ratio, invitee_rebate):
        sql = (f"select * from `superex_broker`.normal_swap_reports_detail where invitation_id={invitation_id} "
               f"and record_id={order_id} "
               f"and inviter_id={upper_user_id} and invitee_id={lower_user_id} and symbol='{symbol}' "
               f"and trade_price={str(trade_price)} and trade_volume={str(trade_volume)} and in_amount={str(in_amount)} "
               f"and deal_amount={str(deal_amount)} and fee={str(fee)} "
               f"and inviter_rebate_ratio={str(inviter_rebate_ratio)} and inviter_rebate={str(inviter_rebate)} "
               f"and invitee_rebate_ratio={str(invitee_rebate_ratio)} and invitee_rebate={str(invitee_rebate)}")
        return self._db.query(sql)

    @Tools.assert_order
    def assert_normal_spot_record(self, order_id, lower_user_id, symbol, trade_type, deal_amount, trade_volume,
                                  fee, usdt_fee, role, fee_currency, status, invitation_id, upper_user_id,
                                  inviter_price, inviter_usdt_price,
                                  invitee_price, invitee_usdt_price, correction_status):
        sql = (f"select * from `superex_broker`.normal_spot_record where order_id={order_id} "
               f"and user_id={lower_user_id} and symbol='{symbol}' and trade_type={trade_type} "
               f"and deal_amount={str(deal_amount)} and trade_volume={str(trade_volume)} and fee={str(fee)} "
               f"and usdt_fee={str(usdt_fee)} "
               f"and role={role} and fee_currency='{str(fee_currency)}' and status={status} "
               f"and invitation_id={invitation_id} and inviter_id={upper_user_id} and inviter_price={str(inviter_price)} "
               f"and inviter_usdt_price={str(inviter_usdt_price)} "
               f"and invitee_price={str(invitee_price)} and invitee_usdt_price={str(invitee_usdt_price)} "
               f"and correction_status={correction_status}")

        return self._db.query(sql)

    @Tools.assert_order
    def assert_normal_spot_reports_detail(self, invitation_id, order_id, upper_user_id, lower_user_id, symbol,
                                          trade_price, trade_volume,
                                          in_amount, deal_amount, fee, usdt_fee, inviter_rebate_ratio, inviter_rebate,
                                          invitee_rebate_ratio, invitee_rebate):
        sql = (f"select * from `superex_broker`.normal_spot_reports_detail where invitation_id={invitation_id} "
               f"and record_id={order_id} "
               f"and inviter_id={upper_user_id} and invitee_id={lower_user_id} and symbol='{symbol}' "
               f"and trade_price={str(trade_price)} and trade_volume={str(trade_volume)} "
               f"and in_amount={str(in_amount)} "
               f"and deal_amount={str(deal_amount)} and fee={str(fee)} and usdt_fee={str(usdt_fee)} "
               f"and inviter_rebate_ratio={str(inviter_rebate_ratio)} and inviter_rebate={str(inviter_rebate)} "
               f"and invitee_rebate_ratio={str(invitee_rebate_ratio)} and invitee_rebate={str(invitee_rebate)}")
        return self._db.query(sql)

    @Tools.assert_order
    def assert_swap_record(self, order_id, lower_user_id, symbol, trade_type, deal_amount, trade_price, trade_volume,
                           profit, fee, role, fee_currency, status, invitation_id, broker_id, upper_user_id,
                           upper_profit, lower_profit, correction_status):
        sql = (f"select * from `superex_broker`.swap_record where order_id={order_id} "
               f"and user_id={lower_user_id} and symbol='{symbol}' and trade_type={trade_type} "
               f"and deal_amount={str(deal_amount)} and trade_price={str(trade_price)} "
               f"and trade_volume={str(trade_volume)} and profit={str(profit)} and fee={str(fee)} "
               f"and role={role} and fee_currency='{fee_currency}' and status={status} "
               f"and invitation_id={invitation_id} and broker_id={broker_id} and broker_user_id={upper_user_id} "
               f"and broker_price={str(upper_profit)} "
               f"and user_price={str(lower_profit)} and correction_status={correction_status}")

        return self._db.query(sql)

    @Tools.assert_order
    def assert_swap_reports_detail(self, spread_id, channel_id, invitation_id, record_id, broker_id, lower_user_id,
                                   symbol, trade_price, trade_volume, in_amount, deal_amount, fee, broker_rebate_ratio,
                                   broker_rebate, user_rebate_ratio, user_rebate):
        sql = (f"select * from `superex_broker`.swap_reports_detail where spread_id={spread_id} "
               f"and channel_id={channel_id} and invitation_id={invitation_id} and record_id={record_id} "
               f"and broker_id={broker_id} and user_id={lower_user_id} and symbol='{symbol}' "
               f"and trade_price={str(trade_price)} and trade_volume={str(trade_volume)} "
               f"and in_amount={str(in_amount)} and deal_amount={str(deal_amount)} and fee={str(fee)} "
               f"and broker_rebate_ratio={str(broker_rebate_ratio)} and broker_rebate={str(broker_rebate)} "
               f"and user_rebate_ratio={str(user_rebate_ratio)} and user_rebate={str(user_rebate)}")
        return self._db.query(sql)

    @Tools.assert_order
    def assert_spot_record(self, order_id, lower_user_id, symbol, trade_type, deal_amount, trade_price, trade_volume,
                           usdt_fee,
                           fee, role, fee_currency, status, invitation_id, broker_id, upper_user_id, broker_price,
                           broker_usdt_price,
                           user_price, user_usdt_price, correction_status):
        sql = (f"select * from `superex_broker`.spot_record where order_id={order_id} "
               f"and user_id={lower_user_id} and symbol='{symbol}' and trade_type={trade_type} "
               f"and deal_amount={str(deal_amount)} and trade_price={str(trade_price)} and trade_volume={str(trade_volume)} "
               f"and fee={str(fee)} and usdt_fee={str(usdt_fee)} "
               f"and role={role} and fee_currency='{fee_currency}' and status={status} "
               f"and invitation_id={invitation_id} and broker_id={broker_id} and broker_user_id={upper_user_id} "
               f"and broker_price={str(broker_price)} and broker_usdt_price={str(broker_usdt_price)} "
               f"and user_price={str(user_price)} and user_usdt_price={str(user_usdt_price)} "
               f"and correction_status={correction_status}")

        return self._db.query(sql)

    @Tools.assert_order
    def assert_spot_reports_detail(self, spread_id, channel_id, invitation_id, record_id, broker_id, lower_user_id,
                                   symbol, trade_price, trade_volume, in_amount, deal_amount, fee, usdt_fee,
                                   broker_rebate_ratio,
                                   broker_rebate, user_rebate_ratio, user_rebate):
        sql = (f"select * from `superex_broker`.spot_reports_detail where "
               f"spread_id={spread_id} and channel_id={channel_id} and invitation_id={invitation_id} "
               f"and record_id={record_id} and broker_id={broker_id} and user_id={lower_user_id} and symbol='{symbol}' "
               f"and trade_price={str(trade_price)} and trade_volume={str(trade_volume)} "
               f"and in_amount={str(in_amount)} "
               f"and deal_amount={str(deal_amount)} and fee={str(fee)} and usdt_fee={str(usdt_fee)} "
               f"and broker_rebate_ratio={str(broker_rebate_ratio)} and broker_rebate={str(broker_rebate)} "
               f"and user_rebate_ratio={str(user_rebate_ratio)} and user_rebate={str(user_rebate)}")
        return self._db.query(sql)


class DeleteData:
    def __init__(self, ids: list):
        self._db = MysqlDB()
        self.ids = f"({str(ids).replace('[', '').replace(']', '')})"

    def delete(self):
        sql = f"DELETE FROM normal_spot_record where user_id {self.ids}"
        self._db.execute(sql)
        sql = f"DELETE FROM normal_spot_reports_detail where user_id {self.ids}"
        self._db.execute(sql)
        sql = f"DELETE FROM normal_spot_reports_invitee_all  where user_id {self.ids}"
        self._db.execute(sql)
        sql = f"DELETE FROM normal_spot_reports_invitee_day where user_id {self.ids}"
        self._db.execute(sql)
        sql = f"DELETE FROM normal_spot_reports_inviter_all where user_id {self.ids}"
        self._db.execute(sql)
        sql = f"DELETE FROM normal_spot_reports_inviter_day where user_id {self.ids}"
        self._db.execute(sql)
        sql = f"DELETE FROM normal_swap_record  where user_id {self.ids}"
        self._db.execute(sql)
        sql = f"DELETE FROM normal_swap_reports_detail  where user_id {self.ids}"
        self._db.execute(sql)
        sql = f"DELETE FROM normal_swap_reports_invitee_all where user_id {self.ids}"
        self._db.execute(sql)
        sql = f"DELETE FROM normal_swap_reports_invitee_day  where user_id {self.ids}"
        self._db.execute(sql)
        sql = f"DELETE FROM normal_swap_reports_inviter_all  where user_id {self.ids}"
        self._db.execute(sql)
        sql = f"DELETE FROM normal_swap_reports_inviter_day where user_id {self.ids}"
        self._db.execute(sql)
        sql = f"Delete from spot_record  where user_id {self.ids}"
        self._db.execute(sql)
        sql = f"Delete from spot_reports_broker_all where user_id {self.ids}"
        self._db.execute(sql)
        sql = f" where user_id {self.ids}"
        self._db.execute(sql)
        sql = f" where user_id {self.ids}"
        self._db.execute(sql)

        sql = f" where user_id {self.ids}"
        self._db.execute(sql)
        sql = f" where user_id {self.ids}"
        self._db.execute(sql)


if __name__ == '__main__':
    t = BrokerReport()
    # a = t.get_normal_swap_reports_invitee_all('18646', '202211044')
    # print(a)
    d = DeleteData([1, 2, 3])
