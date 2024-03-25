# _*_ coding: utf-8 _*_
# Time:     2023/12/7 11:09
# Author:   Otter.Lin
# Describe:

# 保留 10 位小数
# 8000 - 9000  波动的144 个点
# 6000 - 15000 144个点的波动
# 2000 - 15000 波动
# 0-15000 波动   一次触底 倒数第二个点8000
# 0-15000 波动   二次触底 倒数第二个点8000
from utils.context_function.time import TimeUtils
from random import uniform

now = TimeUtils().get_now_time(time_type='datetime')
data_list = list()
ba_data = list()
for x in range(0, 144):
    number = round(uniform(6000, 15000), 6)
    dt = TimeUtils().calculate_time(now, minutes=x * 10)
    tm = TimeUtils().timestamp_convert(dt) * 1000
    data = {
        "btcAmount": 44.230435275740557,
        "usdtPrice": number,
        "windowStart": tm
    }
    data_list.append(data)
print(data_list)
from demjson import encode

print(encode(data_list))
print(encode(ba_data))

ba_data = list()
for x in range(0, 180):
    number = round(uniform(900, 1200), 6)

    ba_dt = TimeUtils().calculate_time(now, days=-180 + x)
    ba_t = TimeUtils().timestamp_convert(ba_dt) * 1000

    ba = {
        "time": ba_t,
        "main": number,
        "card": 0.0,
        "margin": 0.0,
        "isolatedMargin": 0.0,
        "future": 0.0,
        "delivery": 0.0,
        "saving": 0.0,
        "toption": 0.0,
        "total": number
    }
    ba_data.append(ba)
print(encode(ba_data))

a = '1'
b = None

if a:
    print(111111111111111111111)

a ={"code":200,"data":{"OORT":"5.75308"}}
print(a['data']['OORT'])
is_assert_upper, is_assert_lower = False,False
print(is_assert_lower,is_assert_upper)