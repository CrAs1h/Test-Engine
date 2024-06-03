# _*_ coding: utf-8 _*_
# Time:     2024/6/3 16:16
# Author:   Otter.Lin
# Describe:

from model.superex_free_trade import SuperexFreeTrade


class FreeTradeUtils:
    @staticmethod
    def get_chain(chain_name: str):
        result = SuperexFreeTrade.chain(name=chain_name.upper())
        if len(result) != 1:
            raise ValueError('未查询到链信息或者存在多条记录')
        return result[0]

    def get_chain_trade_config(self, chain_name: str):
        """
        获取链交易信息
        :param chain_name:
        :return:
        """
        chain_id = self.get_chain(chain_name)['id']
        result = SuperexFreeTrade.chain_trade_config(chain_id=chain_id)
        if len(result) != 1:
            raise ValueError('未查询到链信息或者存在多条记录')
        return result[0]


if __name__ == '__main__':
    FreeTradeUtils().get_chain_trade_config('erc20')
