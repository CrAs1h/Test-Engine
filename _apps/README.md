# TEST_ENGINE_API

#### 安装教程

```text
CMD执行命令安装虚拟环境包：pip install virtualenv
CMD执行命令安装虚拟Windows环境包：pip install virtualenvwrapper-win
CMD执行命令创建虚拟环境：mkvirtualenv test_engine_api
配置Pycharm环境：File --> Setting --> 搜索 Project Interpreter--> 点击右侧【Add】 --> Existing environment[已经存在的虚拟环境] 选择[c:\user\[你的系统登录用户]\Envs\shall_buy_test_V2\Script\python.exe]

重启Pycharm 打开 Termainal命令行工具，在命令行工具的开头显示(test_engine_api) C:\Users\Administrator\PycharmProjects\shall_buy_test_V2> 代表配置正常

进入虚拟环境：Pycharm Termaina 中 workon test_engine_api
导出虚拟环境的包: pip freeze > requirements.txt 
安装虚拟环境的包：pip install -r requirements.txt
服务器应用虚拟环境：virtualenv + source 进入新环境后
```