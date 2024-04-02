# _*_ coding: utf-8 _*_
# Time:     2024/3/29 10:49
# Author:   Otter.Lin
# Describe: frank 的数据迁移任务
from random import choice, uniform, randint

import allure

from utils.context_function.time import TimeUtils
from utils.database.impala import Impala
from utils.context_function.calculate import Calculate
from utils.logging.log_decorator import INFO
from utils.database.mysql_control import MysqlDB
from utils.context_function.context import Context

from model.superex_otc import SuperexOtc
from model.superex_trade import SuperexTrade
from model.superex_big_data import SuperexBigData


@allure.epic("大数据")
@allure.feature("数据迁移")
@allure.severity("Flink任务迁移")
class TestFlinkTaskMigration:
    # 手续费累计资产
    fee_assets = dict()
    # todo 需要过滤的做市商ID
    diff_id = [20221021]
    db = MysqlDB()
    imp = Impala('ads')

    def setup_class(self):
        self.yesterday_time = TimeUtils().calculate_time(time_format='D', time_type='datetime', days=-1)
        self.today_time = TimeUtils().get_now_time('D', 'datetime')
        self.current_hours = str(TimeUtils().get_now_time('h', 'datetime'))
        self.previous_hours = str(TimeUtils().calculate_time(time_type='datetime', time_format='h', hours=-1))

    @allure.story("平台手续费统计结果表")
    def test_platform_fee_sum(self):
        temp = {
            'spot': 0,
            'spot_usdt': 0,
            'swap': 0,
            'swap_usdt': 0,
            'wallet': 0,
            'wallet_usdt': 0,
        }
        # 获取手续费
        spot_result = SuperexTrade().spot_finance_record(
            create_time=f">= '{self.today_time}'",
            status=1,
            operation=6,
        )
        swap_result = SuperexTrade().swap_front_finance_record(
            create_time=f">= '{self.today_time}'",
            status=1,
            operation='in (5,6)'
        )
        wallet_result = SuperexTrade().user_currency_order(
            update_time=f">= '{self.today_time}'",
            type=2,
            status=2
        )
        self.add_data(spot_result, 1)
        self.add_data(swap_result, 2)
        self.add_data(wallet_result, 3)
        # 我计算的结果
        INFO.logger.info('我的计算结果：')
        INFO.logger.info(self.fee_assets)

        # 清除价格为0的数据
        clear_key = {}
        for currency, item in self.fee_assets.items():
            for key, value in item.items():
                if "usdt" in key and value == 0:
                    clear_key[currency] = True
                    break
        for key in clear_key:
            TestFlinkTaskMigration.fee_assets.pop(key)

        # 开始断言
        for currency, value in self.fee_assets.items():
            # frank 计算出来的结果
            imp_result = self.imp.query(
                f"SELECT * FROM `ads`.`ads_platform_fee_statistics` "
                f"where dt='{str(self.today_time)[:10]}' and currency='{currency}'",
                is_print=True
            )
            if len(imp_result) > 0:
                for name in temp.keys():
                    try:
                        _sum = value[name]
                    except KeyError:
                        _sum = 0
                    if name == 'spot':
                        imp_name = 'spot_fee'
                    elif name == 'spot_usdt':
                        imp_name = 'spot_fee_usdt'
                    elif name == 'swap':
                        imp_name = 'swap_fee'
                    elif name == 'swap_usdt':
                        imp_name = 'swap_fee_usdt'
                    elif name == 'wallet':
                        imp_name = 'wallet_fee'
                    elif name == 'wallet_usdt':
                        imp_name = 'wallet_fee_usdt'
                    else:
                        raise ValueError('name error')
                    # 因为有价格误差，跳过了USDT类型的判断
                    if 'usdt' not in imp_name:
                        assert imp_result[0][imp_name] == _sum

            else:
                raise AssertionError(f'无法查询到imp的数据结果')
        # wade 计算出来的结果
        bigdata_result = SuperexBigData().platform_fee_sum(
            window_start=self.today_time,
            currency='usdt'
        )

    def test_add_data(self):
        # todo 设置要增加的数量
        now_date = TimeUtils().get_now_time()

        count = 10
        yesterday = TimeUtils().calculate_time(days=-1)
        userid_list = [20221121, 20221021]
        price = [10.1231, 10.1, 10.5]
        coin_list = ['trx', 'usdt', 'btc', 'eth', 'dogs']
        op = [1, 2, 3, 4, 5, 6]
        # 现货
        for _ in range(0, count):
            coin = choice(coin_list)
            sql = (f"INSERT INTO `superex_trade`.`spot_finance_record` VALUES ({Context().get_random_order_no(5)},"
                   f" 1, {choice(userid_list)},{Context().get_random_order_no(5)}, '{coin}', '{coin}',{choice(price)},"
                   f" {choice(op)},  {round(uniform(2, 5), 5)}, {choice([1, 0])}, '{now_date}', NULL)")
            self.db.execute(sql)
        # 钱包
        type_list = [1, 2, 3, 4, 11, 12]
        for _ in range(0, count):
            sql = (f"INSERT INTO `superex_trade`.`user_currency_order` (`id`, `user_id`, `currency_chain_id`,"
                   f" `protocol`, `currency`, `from_address`, `to_address`, `tx_id`, `amount`, `new_price`, "
                   f"`fee`, `gas`, `total`, `type`, `status`, `nonce`, `is_exception`, `inflow_min`,"
                   f" `confirmation_amount`, `block_time`, `reject_reason`, `exception_reason`, `create_time`,"
                   f" `updater`, `update_time`, `token_id`, `is_collect`, `latest_notes`) VALUES (,  "
                   f"{choice(userid_list)}, 14, 'TEST', {choice(coin_list)}, "
                   f"'0xe951de7410782d4ba02aa9cbc8e0222bbfd06f74', '0xf94e4078f15f71d74a3489ca48a3f2dcfb757c09',"
                   f" '0x98c1e9dee724017a9064bf4079f152ff5e9b1346367c1e4f47f5357aec96e0e7',"
                   f"{round(uniform(2, 5), 5)}, {round(uniform(2, 5), 5)}, {round(uniform(2, 5), 5)}, "
                   f"{round(uniform(2, 5), 5)}, {round(uniform(2, 5), 5)}, {choice(type_list)},"
                   f" {randint(1, 6)}, {randint(0, 1)}, 0, NULL, 6, '{now_date}', NULL, NULL,"
                   f" '{now_date}', NULL, '{now_date}', NULL, 0, NULL);")
        # 合约
        coin_list = ['trx', 'btc', 'eth', 'dogs']
        for _ in range(0, count):
            sql = (f"INSERT INTO `superex_trade`.`swap_front_finance_record` (`id`, `tenant_id`, `user_id`, "
                   f"`order_id`, `symbol`, `currency`, `operation`, `price`, `volume`, `amount`, `status`, "
                   f"`create_time`) VALUES ({Context().get_random_order_no(5)}, 1, {choice(userid_list)},"
                   f" {Context().get_random_order_no(5)}, '{choice(coin_list) + '_usdt'}', 'usdt', {randint(1, 6)}, "
                   f"{choice(price)}, {randint(1, 10)}, {round(uniform(2, 5), 5) * -1}, {randint(0, 1)}, "
                   f"'{now_date}')")
            self.db.execute(sql)

    def add_data(self, order_list: list, order_type: int = 1):
        """
        :param order_list:
        :param order_type:
        :return:
        """
        for order in order_list:
            if order['user_id'] in self.diff_id:
                continue
            if order_type == 1:
                # 现货
                currency = order['currency']
                amount = abs(order['amount'])
                usdt_amount = Calculate().change_usdt_amount(amount, currency)
                if self.fee_assets.__contains__(currency):
                    if TestFlinkTaskMigration.fee_assets[currency].__contains__('spot'):
                        TestFlinkTaskMigration.fee_assets[currency]['spot'] = self.fee_assets[currency]['spot'] + amount
                        TestFlinkTaskMigration.fee_assets[currency]['spot_usdt'] = self.fee_assets[currency][
                                                                                       'spot_usdt'] + usdt_amount
                    else:
                        TestFlinkTaskMigration.fee_assets[currency]['spot'] = amount
                        TestFlinkTaskMigration.fee_assets[currency]['spot_usdt'] = usdt_amount
                else:
                    TestFlinkTaskMigration.fee_assets[currency] = dict()
                    TestFlinkTaskMigration.fee_assets[currency]['spot'] = amount
                    TestFlinkTaskMigration.fee_assets[currency]['spot_usdt'] = usdt_amount
            elif order_type == 2:
                # 合约
                currency = str(order['symbol']).split('_')[1]
                amount = abs(order['amount'])
                usdt_amount = Calculate().change_usdt_amount(amount, currency)
                if self.fee_assets.__contains__(currency):
                    if TestFlinkTaskMigration.fee_assets[currency].__contains__('swap'):
                        TestFlinkTaskMigration.fee_assets[currency]['swap'] = self.fee_assets[currency]['swap'] + amount
                        TestFlinkTaskMigration.fee_assets[currency]['swap_usdt'] = self.fee_assets[currency][
                                                                                       'swap_usdt'] + usdt_amount
                    else:
                        TestFlinkTaskMigration.fee_assets[currency]['swap'] = amount
                        TestFlinkTaskMigration.fee_assets[currency]['swap_usdt'] = usdt_amount
                else:
                    TestFlinkTaskMigration.fee_assets[currency] = dict()
                    TestFlinkTaskMigration.fee_assets[currency]['swap'] = amount
                    TestFlinkTaskMigration.fee_assets[currency]['swap_usdt'] = usdt_amount
            elif order_type == 3:
                # 钱包
                currency = str(order['currency']).split('_')[1]
                amount = abs(order['fee'])
                price = order['new_price']
                usdt_amount = amount * price
                if self.fee_assets.__contains__(currency):
                    if TestFlinkTaskMigration.fee_assets[currency].__contains__('wallet'):
                        TestFlinkTaskMigration.fee_assets[currency]['wallet'] = self.fee_assets[currency][
                                                                                    'wallet'] + amount
                        TestFlinkTaskMigration.fee_assets[currency]['wallet_usdt'] = self.fee_assets[currency][
                                                                                         'wallet_usdt'] + usdt_amount
                    else:
                        TestFlinkTaskMigration.fee_assets[currency]['wallet'] = amount
                        TestFlinkTaskMigration.fee_assets[currency]['wallet_usdt'] = usdt_amount
                else:
                    TestFlinkTaskMigration.fee_assets[currency] = dict()
                    TestFlinkTaskMigration.fee_assets[currency]['wallet'] = amount
                    TestFlinkTaskMigration.fee_assets[currency]['wallet_usdt'] = usdt_amount
            else:
                raise ValueError('order_type maybe in 1,2,3')

    def test_platform_statistics(self):
        """
        平台数据统计
        入金人数：当天进行站内充值、链上充值 、P2P购买行为的用户，数量 +1，同一个UID入金多次数量只算1次
        充值入金人数：当天所有用户通过链上充值的人数，同一个UID只算1次
        首次入金人数：当天进行首次站内充值、链上充值或P2P购买的用户，数量 +1，同一个UID数量只算1次
        总入金金额：当天所有用户站内充值、链上充值和P2P购买的币种数量，折合为USDT
        总净入金金额 = 链上充值 - 链上提币
        充值入金金额：当天所有用户通过链上充值的币种数量，折合USDT
        :return:
        """
        # 统计数据
        statistics = {
            'in_user': 0,
            'charge_in_user': 0,
            'first_in_user': 0,
            'in_amount': 0,
            'net_amount': 0,
            'charge_in_amount': 0
        }
        in_user_list = set()
        charge_user_list = set()

        # 获取OTC 订单
        otc_result = SuperexOtc().otc_order(
            order_status=3,
            update_time=f"between '{self.yesterday_time}' and  '{self.today_time}'"
        )
        # 获取充值订单数据
        charge_result = SuperexTrade().user_currency_order(
            status=2,
            type='in (1,2,11)',
            create_time=f"between '{self.yesterday_time}' and  '{self.today_time}'"
        )
        for order in otc_result:
            buyer_id = order['buyer_id']
            creator = order['creator']
            currency = order['currency']
            quantity = order['quantity']
            currency_estimation = order['currency_estimation']
            # 等于才是买，不等于是卖
            if buyer_id == creator:
                # # 排除做市商
                # if buyer_id in self.diff_id:
                #     continue

                # 入金人数
                in_user_list.add(buyer_id)
                # 合计总入金
                statistics['in_amount'] = statistics['in_amount'] + currency_estimation

        # 链上充值人数
        online_user = set()
        # 计算净充值
        in_amount = 0
        out_amount = 0
        for order in charge_result:
            order_type = order['type']
            user_id = order['user_id']
            currency = order['currency']
            amount = order['amount']
            charge_user_list.add(user_id)
            price = order['new_price']
            # if user_id in self.diff_id:
            #     continue
            # 统计链上充值人数
            if order_type == 1:
                online_user.add(user_id)
                # 净充值计算
                in_amount += price * amount
            elif order_type == 2:
                out_amount +=  price * amount
            else:
                pass

            if order_type in [1, 11]:
                # 入金人数
                in_user_list.add(user_id)
                # 合计总入金
                statistics['in_amount'] = statistics['in_amount'] + price * amount

        # 查找重复ID,来判断是不是首次充值
        charge_list = self.db.query(
            f"select DISTINCT(user_id) "
            f"from `superex_trade`.user_currency_order "
            f"where status=2 and type in (1,2,11) and create_time<= '{self.yesterday_time}'"
        )
        otc_list = self.db.query(
            f"select DISTINCT(buyer_id) "
            f"from `superex_otc`.otc_order "
            f"where order_status=3 and create_time<= '{self.yesterday_time}' "
            f"and buyer_id <> creator"
        )
        first_user_id = in_user_list.copy()
        for item in charge_list:
            user_id = item['user_id']
            if user_id in first_user_id:
                first_user_id.pop()
        for item in otc_list:
            buyer_id = item['buyer_id']
            if buyer_id in first_user_id:
                first_user_id.pop()
        # 合并数据
        statistics['in_user'] = len(in_user_list)
        statistics['charge_in_user'] = len(online_user)
        statistics['first_in_user'] = len(first_user_id)
        statistics['net_amount'] = in_amount - out_amount
        statistics['charge_in_amount'] = in_amount

        INFO.logger.warning(statistics)
        # 开始断言数据
        re = self.imp.query(
            sql=f"select * from ads. ads_platform_deposit_statistics where dt='{str(self.yesterday_time)[:10]}'",
            is_print=True
        )
        if len(re) >= 1:
            assert statistics['in_user'] == re[0]['number']
            assert statistics['charge_in_user'] == re[0]['recharge_number']
            assert statistics['first_in_user'] == re[0]['new_number']
            assert statistics['in_amount'] == re[0]['total_usdt']
            assert statistics['net_amount'] == re[0]['net_usdt']
            assert statistics['charge_in_amount'] == re[0]['recharge_usdt']
        else:
            raise ValueError('没有找到imp的数据或者找到多条数据')

    def test_deposit_add_data(self):
        """
        添加平台出入金基础数据
        :return:
        """
        # todo 设置要增加的数量
        count = 10
        now_date = TimeUtils().get_now_time()
        yesterday = TimeUtils().calculate_time(days=-1)
        userid_list = [20221121,  randint(999999, 123112312)]
        price = [10.1231, 10.1, 10.5]
        coin_list = ['trx', 'usdt', 'btc', 'eth', 'dogs']
        op = [1, 2, 3, 4, 5, 6]
        # 钱包
        type_list = [1, 2, 3, 4, 11, 12]
        for _ in range(0, count):
            sql = (f"INSERT INTO `superex_trade`.`user_currency_order`  (`user_id`, `currency_chain_id`, "
                   f"`protocol`, `currency`, `from_address`, `to_address`, `tx_id`, `amount`, `new_price`,"
                   f" `fee`, `gas`, `total`, `type`, `status`, `nonce`, `is_exception`, `inflow_min`,"
                   f" `confirmation_amount`, `block_time`, `reject_reason`, `exception_reason`, `create_time`,"
                   f" `updater`, `update_time`, `token_id`, `is_collect`, `latest_notes`) "
                   f"VALUES ({choice(userid_list)}, 14, 'TEST', '{choice(coin_list)}', "
                   f"'0xe951de7410782d4ba02aa9cbc8e0222bbfd06f74', '0xf94e4078f15f71d74a3489ca48a3f2dcfb757c09',"
                   f" '0x98c1e9dee724017a9064bf4079f152ff5e9b1346367c1e4f47f5357aec96e0e7',"
                   f"{round(uniform(2, 5), 5)}, {round(uniform(2, 5), 5)}, {round(uniform(2, 5), 5)}, "
                   f"{round(uniform(2, 5), 5)}, {round(uniform(2, 5), 5)}, {choice(type_list)},"
                   f" {randint(1, 6)}, {randint(0, 1)}, 0, NULL, 6, '{yesterday}', NULL, NULL,"
                   f" '{yesterday}', NULL, '{yesterday}', NULL, 0, NULL);")
            self.db.execute(sql)

        # otc
        for _ in range(0, count):
            uid = choice(userid_list)
            sql = (f"INSERT INTO `superex_otc`.`otc_order`  VALUES ({Context().get_random_order_no(5)}, "
                   f"{Context().get_random_order_no(5)}, 0, {uid}, {uid}, {uid}, 20220181, {round(uniform(2, 5), 5)},"
                   f"{round(uniform(2, 5), 5)}, 'hkd', {round(uniform(2, 5), 5)}, '{choice(coin_list)}',"
                   f"{round(uniform(2, 5), 5)}, 13, 'Gssss', '', {randint(1, 2)}, "
                   f"{randint(1, 4)}, '{yesterday}','{yesterday}','{yesterday}','{yesterday}', NULL,"
                   f" '{yesterday}', 0, 15, 20220323, 0)")
            self.db.execute(sql)


if __name__ == '__main__':
    pass
