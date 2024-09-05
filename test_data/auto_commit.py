#!/usr/bin/env python
# -*- coding: utf-8 -*-
# @Author: linlvfei2008@126.com
# @Date: 2024/9/5  17:12
# @Describe:
import subprocess

# print(test_case_path)
subprocess.run(['git', 'add', './test_data/*'])
subprocess.run(["git", 'commit', '-m', '脚本自动提交'])
subprocess.run(['git', 'push'])
