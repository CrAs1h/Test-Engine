# TEST ENGINE

---

## 运行环境

- Python < 3.10.x  `过高可能要更新依赖导致代码不兼容`
- Jdk 1.7 - 1.9
- Allure 2.9.45

## 项目安装教程

### 系统环境安装

- [Windows搭建Python教程] (http://c.biancheng.net/view/4161.html)
- [JDK的最详细的安装教程] (https://www.cnblogs.com/zll-wyf/p/15095664.html)
- [allure的安装及配置] (https://blog.csdn.net/m0_49225959/article/details/117194318)

### 项目依赖安装

1. Linux系统安装虚拟环境  `pip install virtualenv`
2. Windows安装虚拟环境  `pip install virtualenvwrapper-win`
3. 创建虚拟环境  `mkvirtualenv test_engine`
4. Pycharm配置应用虚拟环境  `c:\user\[User]\Envs\test_engine\Script\python.exe`
5. 重启Pycharm 或 在Pycharm Terminal 中  `workon test_engine`  进入虚拟环境
6. 服务器使用 `source` 进入虚拟环境
7. 安装项目依赖包  `pip install -r requirements.txt`

### 安装依赖常见问题

> ###### 安装 demjson 报错
> `error in demjson setup command: use_2to3 is invalid.`
> ###### 解决方法
> `降级后重新安装` `pip install --upgrade setuptools==57.5.0`

> ###### 无法下载 / 下载出错
> * 使用国内镜像源`pip install [包名]==1.8.1 -i https://mirrors.aliyun.com/pypi/simple/`
> * 或从[ 这里 ](https://www.lfd.uci.edu/~gohlke/pythonlibs/)自行下载包后安装

## 执行方法

* 生成测试用例：`python ./utils/read_files_tools/case_automatic_control.py`
* 运行所有测试用例：`python ./run.py`

## 基础功能用法

1. [测试用例模板介绍](./files/README/CaseTemplate.md)
2. [YAML语法介绍](https://blog.csdn.net/qq_39208536/article/details/101210786)
3. [测试用例支持方法字典表](./files/README/Founction.md)
4. [测试用例缓存介绍](./files/README/Cache.md)
5. [配置文件介绍](./files/README/Setting.md)
6. [待开发的功能](./files/README/ProjectTask.md)

## Pytest 介绍

1. [Pytest基础介绍-1](https://geek-docs.com/python/python-pytest/t_lib_100_pytest_index.html)
2. [Pytest基础介绍-2](https://zhuanlan.zhihu.com/p/645829263)

## 框架介绍

```text
实现接口自动化：Python + allure + log + yaml  
框架API：Flask + sqlalchemy
前端页面：Vue.js + elementUI
```

## 基本目录结构

```text
├── cache                                   // 存放文件缓存
├── common                                  // 配置
│   ├── config.yaml                         // 公共配置
│   └── setting.py                          // 环境路径存放区域
├── data                                    // 代理录制的测试用例存放目录
├── files                                   // 上传文件接口所需的文件存放区域
├── logs                                    // 日志
├── locust_case                             // Locust 性能测试脚本
├── report                                  // 测试报告
├── test_case                               // 测试用例代码
├── test_data                               // 测试用例
├── utils                                   // 工具类
│   └── context_function                    // 用例常用方法
│   └── read_files_tools                    // 文件操作
│       └── case_automatic_control.py       // 自动生成测试代码 
│   └── recording           
│       └── mitmproxy_control.py            // 代理录制
├── .gitignore                              // 忽略的文件  
├── README.md                      
├── requirements.txt                        // 项目依赖
├── pytest.ini                              // PYTEST配置文件
└── run.py                                  // 运行入口  
```

## 参考文献及项目

* [Python+pytest+allure+log+yaml+mysql+钉钉企微通知接口自动化框架](https://gitee.com/yu_xiao_qi/pytest-auto-api2/tree/master)
* [pytest-yaml-yoyo](https://gitee.com/yoyoketang/pytest-yaml-yoyo)
