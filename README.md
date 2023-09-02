# TEST_ENGINE

#### 安装教程

```text
CMD执行命令安装虚拟环境包：pip install virtualenv
CMD执行命令安装虚拟Windows环境包：pip install virtualenvwrapper-win
CMD执行命令创建虚拟环境：mkvirtualenv test_engine
配置Pycharm环境：File --> Setting --> 搜索 Project Interpreter--> 点击右侧【Add】 --> Existing environment[已经存在的虚拟环境] 选择[c:\user\[你的系统登录用户]\Envs\shall_buy_test_V2\Script\python.exe]

重启Pycharm 打开 Termainal命令行工具，在命令行工具的开头显示(test_engine) C:\Users\Administrator\PycharmProjects\shall_buy_test_V2> 代表配置正常

进入虚拟环境：Pycharm Termaina 中 workon test_engine
导出虚拟环境的包: pip freeze > requirements.txt 
安装虚拟环境的包：pip install -r requirements.txt
服务器应用虚拟环境：virtualenv + source 进入新环境后
```

#### 用例模板

<table style>
	<tr>
	    <th colspan="2">用例参数</th>
	    <th>用例参数描述</th>
	    <th>是否必填</th>  
	    <th>数据类型</th>  
	</tr>
	<tr>
	    <th rowspan="4">case_common(公共参数)</th>
	    <td>allureEpic</td>
	    <td>用作于@allure.epic(装饰器中的内容</td>
	    <td>True</td>  
	    <td>string</td>
	</tr>
    <tr>
	    <td>allureFeature</td>
	    <td>用作于@allure.feature()装饰器中的内容</td>
	    <td>True</td>  
	    <td>string</td>
	</tr>
	<tr>
	    <td>allureStory</td>
	    <td>用作于@allure.story()装饰器中的内容</td>
	    <td>True</td>  
	    <td>string</td>
	</tr>
<tr>
	    <td>allureSeverity</td>
	    <td>用例等级</td>
	    <td>False</td>  
	    <td>int</td>
	</tr>
	<tr>
	    <th>case_id(用例ID)</th>
	    <td>/</td>
	    <td>每条用例，都需要设置独立的ID，一般推荐以接口名称命名，如上方用例截图中，接口地址为:/api/v1/work/approval/supList,那么推荐用例ID设置为: supList01</td>
	    <td>True</td>  
	    <td>/</td>
	</tr>
	<tr>
	    <th>host</th>
	    <td>/</td>
	    <td>填写host地址，通常host会配置在公共配置中，填写规则:${{host}}，如项目需要用到多个域名，在conf.yaml中配置，假设我们还有一个app域名，则可填写${{app_host}}</td>
	    <td>True</td>  
	    <td>string</td>
	</tr>
	<tr>
	    <th>method</th>
	    <td>/</td>
	    <td>请求方式枚举:GET/POST/DELETE/PUT/PATCH/HEAD/OPTION</td>
	    <td>True</td>  
	    <td>string</td>
	</tr>
	<tr>
	    <th>detail</th>
	    <td>/</td>
	    <td>用例描述，选填，但是建议填写</td>
	    <td style="color:red;">False</td>  
	    <td>string</td>
	</tr>
	<tr>
	    <th>headers</th>
	    <td>/</td>
	    <td>请求头</td>
	    <td>True</td>  
	    <td>Array</td>
	</tr>
	<tr>
	    <th>requestType</th>
	    <td>/</td>
	    <td>请求数据类型: params 、json、file、dataparams: 填写params，则请求时会将参数拼接在url中json: 填写json,则请求的数据类型是json格式的data: 填写data，请求的参数，会以字典的形式请求file: 填写file，通常是用于上传文件的接口</td>
	    <td style="color:red;">False</td>  
	    <td>string</td>
	</tr>
	<tr>
	    <th>is_run</th>
	    <td>/</td>
	    <td>是否执行用例，为空、或者True都会执行</td>
	    <td style="color:red;">False</td>  
	    <td>Bool/None</td>
	</tr>
	<tr>
	    <th rowspan="4">data</th>
	    <td>/</td>
	    <td>请求参数，所有的请求参数，统一都放在data中维护</td>
	    <td>True</td>  
	    <td>Array</td>
	</tr>
	<tr>
	    <td>file</td>
	    <td>当请求类型为file，上传文件接口，编写规则会有些特殊，会新增一个file参数，这里可以填写文件名称</td>
	    <td>True</td>  
	    <td>string</td>
	</tr>
	<tr>
	    <td>data</td>
	    <td>此参数主要用于兼容上传文件的接口，考虑到某些公司上传文件接口，出了文件以外，还会上传其他参数，如果有需要，则填写data参数即可(没有的话，可以不用加此参数)
	    <br>示例：<br>
	    data:<br>
	    &nbsp;&nbsp;&nbsp;&nbsp;file:<br>
	    &nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;files: test.png<br>
	    &nbsp;&nbsp;&nbsp;&nbsp;params:<br>
	    &nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;upload: 0<br>
	    </td>
	    <td style="color:red;">False</td>  
	    <td>string</td>
	</tr>
	<tr>
	    <td>params</td>
	    <td>此参数同样主要用于兼容上传文件的接口，考虑到某些公司上传文件接口，出了文件以外，还会上传其他参数，prams的参数，会拼接在url上(没有可不填)
	    <br>示例：<br>
	    data:<br>
	    &nbsp;&nbsp;&nbsp;&nbsp;file:<br>
	    &nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;files: test.png<br>
	    &nbsp;&nbsp;&nbsp;&nbsp;params:<br>
	    &nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;upload: 0<br>
	    </td>
	    <td style="color:red;">False</td>  
	    <td>string</td>
	</tr>
	<tr>
	    <td>dependence_case</td>
	    <td>/</td>
	    <td>是否有依赖业务，为空或者False都表示没有依赖</td>
	    <td style="color:red;">False</td>  
	    <td>Bool/None</td>
	</tr>
	<tr>
	    <td rowspan="5">dependence_case_data(依赖参数)</td>
	    <td>case_id</td>
	    <td>依赖的case_id</td>
	    <td>True</td>  
	    <td>string</td>
	</tr>
	<tr>
	    <td>dependent_type</td>
	    <td>依赖的数据类型:request、response、sql，比如填写的是resopnse那么就是从依赖接口的响应内容中，提取数据，request则表示请求数据，sql则表示该用例中的sql数据</td>
	    <td>True</td>  
	    <td>string</td>
	</tr>
	<tr>
	    <td>jsonpath</td>
	    <td>jsonpath提取，所有的数据在本框架中统一都是json对象的形式存储,因此依赖的数据，都通过jsonpath提取</td>
	    <td>True</td>  
	    <td>string</td>
	</tr>
	<tr>
	    <td>replace_key</td>
	    <td>替换数据，拿到依赖数据之后，我们需要将获取到的数据，进行内容替换，同样使用jsonpath的方式
通过relace_key 去替换 case 中的 XX参数
</td>
	    <td>True</td>  
	    <td>string</td>
	</tr>
	<tr>
	    <td>set_cache</td>
	    <td>将内容存入缓存，这个是自定义的缓存名称</td>
	    <td>True</td>  
	    <td>string</td>
	</tr>
	<tr>
	    <td rowspan="4">assert (断言)</td>
	    <td>jsonpath</td>
	    <td>使用jsonpath方式提取响应或sq1中的内容</td>
	    <td>True</td>  
	    <td>string</td>
	</tr>
	<tr>
	    <td>type</td>
	    <td>断言类型:==、!=、IN、ONTIN</td>
	    <td>True</td>  
	    <td>string</td>
	</tr>
	<tr>
	    <td>value</td>
	    <td>期望值</td>
	    <td>True</td>  
	    <td>string/int</td>
	</tr>
	<tr>
	    <td>AssertType</td>
	    <td>断言类型，为空则表示响应断言，SQL则表示数据库断言</td>
	    <td>True</td>  
	    <td>string/None</td>
	</tr>
	<tr>
	 <td>sql</td>
	    <td>/</td>
	    <td>用例中需要填写的sql数据</td>
	    <td style="color:red;">False</td>  
	    <td>List</td>
	</tr>
<tr>
	    <td rowspan="5">teardown(后置处理)</td>
	    <td>case_id</td>
	    <td>依赖的case_id</td>
	    <td>True</td>  
	    <td>string</td>
	</tr>
	<tr>
	    <td>dependent_type</td>
	    <td>依赖的数据类型:request、response、sql、cache</td>
	    <td>True</td>  
	    <td>string</td>
	</tr>
	<tr>
	    <td>jsonpath</td>
	    <td>jsonpath提取，所有的数据在本框架中统一都是json对象的形式存储,因此依赖的数据，都通过jsonpath提取,与cache_data二选一</td>
	    <td>True</td>  
	    <td>string</td>
	</tr>
	<tr>
	    <td>cache_data</td>
	    <td>cache名称,与JSONPATH二选一</td>
	    <td>True</td>  
	    <td>string</td>
	</tr>
	<tr>
	    <td>replace_key</td>
	    <td>替换数据，拿到依赖数据之后，我们需要将获取到的数据，进行内容替换，同样使用jsonpath的方式</td>
	    <td>True</td>  
	    <td>string</td>
	</tr>
</table>

#### 常用方法

| 方法名${{get_female_name()}} | 描述            |
|---------------------------|---------------|
| random_int                | 生成0-5000的随机数  |
| get_phone                 |               |
| get_id_number             |               |
| get_female_name           |               |
| get_male_name             |               |
| get_email                 |               |
| get_address               |               |
| get_company               |               |
| get_random_context        | 生成随机内容文本      |
| get_password              | 生成长度为6的密码.纯数字 |
| get_time                  | 计算当前时间        |
| today_date                | 获取今日0点整时间     |
| get_bank_card             |               |
|                           |               |
|                           |               |
|                           |               |

```text
常见问题：
  error in demjson setup command: use_2to3 is invalid.
  pip install --upgrade setuptools==57.5.0
```