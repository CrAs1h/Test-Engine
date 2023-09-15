# YCSB MONGODB

## 执行命令

`ycsb [command] [database] [options]`

> #### COMMAND：

| 参数名称  | 描述     | 示例  |
|-------|--------|-----|
| load  | 载入测试数据 | /   |
| run   | 执行测试过程 | /   |
| shell | 交互模式   | /   |

> #### DATABASE:指定测试的数据库场景，例如mongodb, cassandra, memcached等。

> #### OPTIONS

| 参数名称      | 描述                             | 示例        |
|-----------|--------------------------------|-----------|
| -P        | 指定workload文件，相对路径或者绝对路径        | file      |
| -cp       | 指定额外的Java classpath            | path      |
| -jvm-args | 指定额外的JVM参数                     | args      |
| -p        | 设置ycsb配置项，会覆盖workload文件的配置项    | key=value |
| -s        | 运行时的中间状态打印到stderr中             | /         |
| -target   | 表示1s中总共的操作次数                   | 10        |
| -threads  | 设置ycsb client的并发测试线程数，默认是1，单线程 | 10        |

## 运行命令

### 加载数据

> `ycsb load mongodb -s -P workloads/workloada -threads 10 -p mongodb.url=mongodb://ycsb_user:ycsb_999@192.168.10.245:27017/ycsb -p recordcount=100000 -p operationcount=100000
`

***每一次执行LOAD前先清理之前的数据***

### 运行测试

> `ycsb run mongodb -s -P workloads/workloada -threads 10 -p mongodb.url=mongodb://ycsb_user:ycsb_999@192.168.10.245:27017/ycsb -p operationcount=100000`

## 默认配置文件参数介绍

| 配置文件      | 描述                            | 
|-----------|-------------------------------|
| workloada | 读写均衡型，50%/50%，Reads/Writes    |
| workloadb | 读多写少型，95%/5%，Reads/Writes     |
| workloadc | 只读型，100%，Reads                | 
| workloadd | 读最近写入记录型，95%/5%，Reads/insert  | 
| workloade | 扫描小区间型，95%/5%，scan/insert     | 
| workloadf | 读写入记录均衡型，50%/50%，Reads/insert |

## 配置文件参数介绍

| 参数名                 | 描述                                    | 
|---------------------|---------------------------------------|
| recordcount         | YCSB load阶段加载的记录条数                    |
| operationcount      | YCSB run阶段执行的操作总数                     |
| workload            | workload实现类                           | 
| readallfields       | 查询时是否读取记录的所有字段                        | 
| readproportion      | 读操作的百分比                               | 
| updateproportion    | 更新操作的百分比                              |
| scanproportion      | 插入操作的百分比                              |
| requestdistribution | 请求分布模式，uniform, zipfian, latest三种分布模式 |

## 报告参数解析

| 配置文件                      | 描述                       | 
|---------------------------|--------------------------|
| RunTime(ms)               | 数据加载所用时间,单位毫秒(ms)        |
| Throughput(ops/sec):      | 吞吐量,即ops(每秒操作次数)         |
| Operations                | 操作的总次数                   | 
| AverageLatency(us)        | 平均响应延时,单位是微秒(us)         | 
| MinLatency(us)            | 最小响应时间,单位是微秒(us)         | 
| MaxLatency(us)            | 最大响应时间,单位是微秒(us)         |
| 95thPercentileLatency(us) | 95%的操作延时,单位是微秒(us)       | 
| 99thPercentileLatency(us) | 99%的操作延时,单位是微秒(us)       |
| Return=OK                 | 成功返回数,这个值不符合测试要求,则证明测试失败 |

* ***[OVERALL]*** 加载所有
* ***[READ]*** 读取
* ***[insert]*** 插入
* ***[UPDATE]*** 更新

## Mongo压测性能(10线程50%读写10W数据)

> ![avatar](../IMAGES/theads_10_dataa.png)

> [10线程 - 10W数据 载入数据结果](load.log)

> [10线程 - 10W数据 - 50%读写 执行结果](run.log)

## 建立账户以及提权

> `use ycsb`<br>
> `db.createUser({user: 'ycsb_user', pwd: 'ycsb_999', roles: [{role: 'dbAdmin', db: 'ycsb'}]})`<br>
> `db.grantRolesToUser("ycsb_user", [{role: "readWrite", db: "ycsb"}, {role: "dbAdmin", db: "ycsb"}])`

## 参考文献

* [YCSB GitHub](https://github.com/brianfrankcooper/YCSB)
* [YCSB数据库性能测试工具](https://www.jianshu.com/p/66937631bf0b)
* [mongodb ycsb](https://blog.51cto.com/u_16175475/7083624)