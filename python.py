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

a = Decimal('0.001111')
# 保留 10 位小数
print(Decimal("{:.3f}".format(a)))
import re

pattern = re.compile("'\\$cache\\{test_111}'")
cache_data = 200
value = "{'tt2': 'sInJhdGUiOjEwfV19.5NA24TQBHQj5ndK-p_a_hAhr35BR1VWDfEGMs3Cho8c', 'ket': '$cache{test_111}'}"
a = re.sub(pattern, str(cache_data), value)
print(a)
