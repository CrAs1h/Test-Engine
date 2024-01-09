# _*_ coding: utf-8 _*_
# Time:     2023/12/7 11:09
# Author:   Otter.Lin
# Describe:
a = {}
b = {'btc': 1, 'eth': 2}
c = {'eth': 2, 'ltc': 33}
d = {'eth': 2, "ff": 1}

t = a | b | c | d
print(t)

from decimal import Decimal
a = {
"a" : str(Decimal('1e-8'))}
print(a)
from json import dumps,loads
print( dumps(a))
# 保留 10 位小数
