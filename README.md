# TEST ENGINE
## 运行环境
```text
首先，执行本框架之前，需要搭建好 python、jdk、 allure环境
搭建python教程：http://c.biancheng.net/view/4161.html
搭建jdk环境：https://www.cnblogs.com/zll-wyf/p/15095664.html
安装allure：https://blog.csdn.net/m0_49225959/article/details/117194318
```
## 项目安装教程

1. 安装虚拟环境Linux  `pip install virtualenv`
2. 安装虚拟环境Windows  `pip install virtualenvwrapper-win`
3. 创建虚拟环境  `mkvirtualenv test_engine`
4. Pycharm配置应用虚拟环境  `c:\user\[User]\Envs\test_engine\Script\python.exe`
5. 重启Pycharm 或 在Pycharm Termaina 中  `workon test_engine`  进入虚拟环境
6. 安装项目依赖包  `pip install -r requirements.txt`

### 安装依赖常见问题
##### 安装 demjson 报错
`error in demjson setup command: use_2to3 is invalid.`
##### 解决方法
`降级后重新安装` `pip install --upgrade setuptools==57.5.0`  

---

## 框架介绍

```text
* 1

```

---

## 执行方法

```text

```

---

## 基础功能用法

1. [测试用例模板介绍](./files/README/CaseTemplate.md)
2. [测试用例支持方法字典表](./files/README/Founction.md)
3. [测试用例缓存介绍](./files/README/Cache.md)
4. [配置文件介绍](./files/README/Setting.md)

---

## 参考文献及项目

* [Python+pytest+allure+log+yaml+mysql+钉钉企微通知接口自动化框架](https://gitee.com/yu_xiao_qi/pytest-auto-api2/tree/master)
* [pytest-yaml-yoyo](https://gitee.com/yoyoketang/pytest-yaml-yoyo)

---