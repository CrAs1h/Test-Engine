# _*_ coding: utf-8 _*_
# Time:     2023/12/7 11:09
# Author:   Otter.Lin
# Describe:
a = {}
b = {'btc': 1, 'eth': 2}
c = {'eth': 2, 'ltc': 33}
d = {'eth':2,"ff":1}

t = a | b|c|d
print(t)

from  decimal import Decimal
a= Decimal('0.001111')
# 保留 10 位小数
print( Decimal("{:.3f}".format(a)))