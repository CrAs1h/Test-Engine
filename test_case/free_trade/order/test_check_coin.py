from random import choice

import allure

from utils.requests_tools.request_control import HttpRequest


@allure.epic("自由区")
@allure.feature("自由区")
@allure.severity("blocker")
class TestCheckCoin:
    # 返回数据
    return_data = None

    def test_choose_protocol(self):
        # protocol_list = ['BSC', 'ERC20', 'SOL', 'BRC20', 'ARC20', 'TAP']
        # 第一阶段 BSC, ETH, SOL
        # protocol_list = ['ERC20', 'BSC', 'SOL']
        protocol_list = ['ERC20']
        protocol = choice(protocol_list)

        if protocol == 'ERC20':
            # https://etherscan.io/tokens
            address_list = ['0x0775C81A273B355e6a5b76e240BF708701F00279']
            address = choice(address_list)
            data = self.get_coin_info('ERC20', address)
            return_data = protocol, address, data['currency'], data['currencyFull'], data['currencyDigit'], data[
                'totalSupply']
            TestCheckCoin.return_data = return_data

        elif protocol == 'BSC':
            # https://bscscan.com/tokens
            address_list = ['0xbA2aE424d960c26247Dd6c32edC70B295c744C43', '0xF78D2e7936F5Fe18308A3B2951A93b6c4a41F5e2']
            address = choice(address_list)
            data = self.get_coin_info('BSC', address)
            return_data = protocol, address, data['currency'], data['currencyFull'], data['currencyDigit'], data[
                'totalSupply']
            TestCheckCoin.return_data = return_data

        elif protocol == 'SOL':
            # https://solscan.io/leaderboard/token
            address_list = ['HZ1JovNiVvGrGNiiYvEozEVgZ58xaU3RKwX8eACQBCt3']
            address = choice(address_list)
            data = self.get_coin_info('SOL', address)
            return_data = protocol, address, data['currencyDigit'], data[
                'totalSupply']
            TestCheckCoin.return_data = return_data

        elif protocol == 'BRC20':
            pass

        elif protocol == 'ARC20':
            pass

        elif protocol == 'TAP':
            pass
        else:
            pass

    def get_coin_info(self, protocol, address):
        """
        获取币种脸上信息
        :param protocol:
        :param address:
        :return:
        """
        url = f'http://192.168.66.162:32556/v3/private/wallet-rpc/contract-info'
        result = HttpRequest.get(url=url + f'?protocol={protocol}&contractAddress={address}')

        if result['code'] == 200:
            assert result['code'] == 200
            temp = dict()
            if protocol.upper() in ['ERC20', 'BSC']:
                temp['currency'] = result['data']['symbol']
                temp['currencyFull'] = result['data']['name']
                temp['currencyDigit'] = result['data']['decimals']
                temp['totalSupply'] = result['data']['totalSupply']
            elif protocol.upper() == 'SOL':
                temp['currency'] = 'custom_name'
                temp['currencyFull'] = 'custom_name'
                temp['currencyDigit'] = result['data']['decimals']
                temp['totalSupply'] = result['data']['totalSupply']
            return temp
        else:
            raise ValueError('获取链上信息失败')
