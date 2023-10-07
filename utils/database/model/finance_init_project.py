# _*_ coding: utf-8 _*_
# Time:     2023/9/21 18:21
# Author:   Otter.Lin
# Describe:
from utils.database.mysql_control import MysqlDB
from utils.database.mongo_control import MongoDB
from utils.context_function.time import TimeUtils
from utils.user.user import get_user_ids


class InitProject:

    def __init__(self):
        self._md = MongoDB()
        self._db = MysqlDB()
        self._t = TimeUtils()
        self.user_list_tuple = tuple(get_user_ids())
        self.user_list = get_user_ids()
        self.current_time = self._t.get_current_datetime('s')
        # 初始化的项目 ID
        self.flexed_product_id = None
        self.flexible_product_id = None

    def init_user_account(self, amount: float = 1000):
        """
        初始化资金
        :param amount:初始化资金
        :return:
        """
        sql = (
            f"UPDATE `superex_finance`.account set balance={amount},flexible_balance={amount},frozen_balance={amount} "
            f"where user_id in {self.user_list_tuple}")
        self._db.execute(sql)

    def init_assets_account(self, available: float = 1000):
        """
        初始化 现货 账户
        :param available:
        :return:
        """
        sql = (f"update `superex_trade`.spot_user_assets set available={available} "
               f"where currency='usdt' and user_id in {self.user_list_tuple}")
        self._db.execute(sql)

    def init_platform_account(self, amount: float = 0):
        """
        平台账户初始化
        :param amount:
        :return:
        """
        sql = (
            f"UPDATE `superex_finance`.account set balance={amount},flexible_balance={amount},frozen_balance={amount} "
            f"where user_id in {self.user_list_tuple}")
        self._db.execute(sql)

    def init_flexed_product(self):
        """
        初始化一个定期项目
        :return:
        """
        sql = (f"INSERT INTO `superex_finance`.`product` (`create_time`, `update_time`, `type`, `currency`,"
               f" `day_limit`, `base_apr`, `award_apr`, `award_quota`, `amount_quota`, `subscribe_amount`, "
               f"`low_amount`, `is_pre_redemption`, `state`, `start_time`, `end_time`) "
               f"VALUES ('{self.current_time}','{self.current_time}', 1, 'usdt', 7, 3.77, 0.0000, 0.0000, "
               f"1000000.0000, 0.0000, 1.0000, 1, 1, '{self.current_time}', NULL)")
        self._db.execute(sql)
        sql = "select * from `superex_finance`.`product` order by id desc limit 1"
        self.flexed_product_id = self._db.query(sql)[0]['id']
        for _i in range(0, 10):
            sql = (f"INSERT INTO `superex_finance`.`product_quota` (`create_time`, `update_time`, `level`, `quota`,"
                   f" `product_id`) "
                   f"VALUES ('{self.current_time}', '{self.current_time}', {_i}, 100000.0000, {self.flexed_product_id})")
            self._db.execute(sql)

    def init_flexible_product(self):
        """
        初始化一个活期项目
        :return:
        """
        sql = f"select count(*) as sum from `superex_finance`.product where type=0 and state=1"
        flexible_sum = self._db.query(sql)[0]['sum']
        if flexible_sum == 1:
            # 更新数据
            # 插入自定义数据
            sql = (f"INSERT INTO `superex_finance`.`product` (`create_time`, `update_time`, `type`, `currency`,"
                   f" `day_limit`, `base_apr`, `award_apr`, `award_quota`, `amount_quota`, `subscribe_amount`, "
                   f"`low_amount`, `is_pre_redemption`, `state`, `start_time`, `end_time`) "
                   f"VALUES ('{self.current_time}','{self.current_time}', 0, 'usdt', 0, 2.0, 7.0000, 1000.0000, "
                   f"1000000.0000, 0.0000, 1.0000, 1, 1, '{self.current_time}', NULL)")
            self._db.execute(sql)
            sql = "select * from `superex_finance`.`product` order by id desc limit 1"
            self.flexible_product_id = self._db.query(sql)[0]['id']
            for _i in range(0, 10):
                sql = (f"INSERT INTO `superex_finance`.`product_quota` (`create_time`, `update_time`, `level`, `quota`,"
                       f" `product_id`) "
                       f"VALUES ('{self.current_time}', '{self.current_time}', {_i}, 100000.0000,"
                       f" {self.flexible_product_id})")
                self._db.execute(sql)
        elif flexible_sum == 0:
            # 插入自定义数据
            sql = (f"INSERT INTO `superex_finance`.`product` (`create_time`, `update_time`, `type`, `currency`,"
                   f" `day_limit`, `base_apr`, `award_apr`, `award_quota`, `amount_quota`, `subscribe_amount`, "
                   f"`low_amount`, `is_pre_redemption`, `state`, `start_time`, `end_time`) "
                   f"VALUES ('{self.current_time}','{self.current_time}', 0, 'usdt', 0, 2.0, 7.0000, 1000.0000, "
                   f"1000000.0000, 0.0000, 1.0000, 1, 1, '{self.current_time}', NULL)")
            self._db.execute(sql)
            sql = "select * from `superex_finance`.`product` order by id desc limit 1"
            self.flexible_product_id = self._db.query(sql)[0]['id']
            for _i in range(0, 10):
                sql = (f"INSERT INTO `superex_finance`.`product_quota` (`create_time`, `update_time`, `level`, `quota`,"
                       f" `product_id`) "
                       f"VALUES ('{self.current_time}', '{self.current_time}', {_i}, 100000.0000,"
                       f" {self.flexible_product_id})")
                self._db.execute(sql)
        else:
            raise ValueError('当前存在多个活期项目')

    def run_init(self):
        self.init_user_account(0)
        self.init_assets_account(10000)
        self.init_platform_account(100000)
        self.init_flexed_product()


if __name__ == '__main__':
    i = InitProject()
    i.init_flexed_product()
