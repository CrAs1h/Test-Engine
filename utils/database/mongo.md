# YCSB MONGODB

## 执行命令

```text
ycsb [command] [database] [options]

command选项：
load：载入测试数据。
run：执行测试过程。
shell：交互模式。

database选项：指定测试的数据库场景，例如mongodb, cassandra, memcached等。
options选项：
-P file ：指定workload文件，相对路径或者绝对路径。
-cp path ：指定额外的Java classpath。
-jvm-args args ：指定额外的JVM参数。
-p key=value ：设置ycsb配置项，会覆盖workload文件的配置项。
-s ：运行时的中间状态打印到stderr中。
-target n ：表示1s中总共的操作次数。
-threads n ：设置ycsb client的并发测试线程数，默认是1，单线程。
```


## 运行命令

> `ycsb load mongodb -s -P workloads/workloada -p mongodb.url=mongodb://ycsb_user:ycsb_999@192.168.10.245:27017/ycsb -p recordcount=10000 -p operationcount=10000
`
## 配置文件参数介绍

```text
1）workloada：读写均衡型，50%/50%，Reads/Writes
2）workloadb：读多写少型，95%/5%，Reads/Writes
3）workloadc：只读型，100%，Reads
4）workloadd：读最近写入记录型，95%/5%，Reads/insert
5）workloade：扫描小区间型，95%/5%，scan/insert
6）workloadf：读写入记录均衡型，50%/50%，Reads/insert
```

## 报告参数解析

```text

RunTime(ms): 数据加载所用时间,单位毫秒(ms)
Throughput(ops/sec): 吞吐量,即ops(每秒操作次数)
Operations: 操作的总次数
AverageLatency(us): 平均响应延时,单位是微秒(us)
MinLatency(us): 最小响应时间,单位是微秒(us)
MaxLatency(us): 最大响应时间,单位是微秒(us)
95thPercentileLatency(us): 95%的操作延时,单位是微秒(us)
99thPercentileLatency(us): 99%的操作延时,单位是微秒(us)
Return=OK: 成功返回数,这个值不符合测试要求,则证明测试失败.
[READ]开头的代表只读的操作记录,其他还有例如上面的[insert],[UPDATE]等,
```

## 单线程1W数据报告

```ini
[OVERALL], RunTime(ms), 47092
[OVERALL], Throughput(ops/sec), 212.3502930434044
[TOTAL_GCS_G1_Young_Generation], Count, 2
[TOTAL_GC_TIME_G1_Young_Generation], Time(ms), 8
[TOTAL_GC_TIME_%_G1_Young_Generation], Time(%), 0.016988023443472354
[TOTAL_GCS_G1_Old_Generation], Count, 0
[TOTAL_GC_TIME_G1_Old_Generation], Time(ms), 0
[TOTAL_GC_TIME_%_G1_Old_Generation], Time(%), 0.0
[TOTAL_GCs], Count, 2
[TOTAL_GC_TIME], Time(ms), 8
[TOTAL_GC_TIME_%], Time(%), 0.016988023443472354
[CLEANUP], Operations, 1
[CLEANUP], AverageLatency(us), 2421.0
[CLEANUP], MinLatency(us), 2420
[CLEANUP], MaxLatency(us), 2421
[CLEANUP], 95thPercentileLatency(us), 2421
[CLEANUP], 99thPercentileLatency(us), 2421
[INSERT], Operations, 10000
[INSERT], AverageLatency(us), 4615.3568
[INSERT], MinLatency(us), 1815
[INSERT], MaxLatency(us), 318463
[INSERT], 95thPercentileLatency(us), 7535
[INSERT], 99thPercentileLatency(us), 10783
[INSERT], Return=OK, 10000
```

## 10线程 10W数据量报告
```ini
[OVERALL], RunTime(ms), 50905
[OVERALL], Throughput(ops/sec), 1964.4435713584128
[TOTAL_GCS_G1_Young_Generation], Count, 10
[TOTAL_GC_TIME_G1_Young_Generation], Time(ms), 35
[TOTAL_GC_TIME_%_G1_Young_Generation], Time(%), 0.06875552499754445
[TOTAL_GCS_G1_Old_Generation], Count, 0
[TOTAL_GC_TIME_G1_Old_Generation], Time(ms), 0
[TOTAL_GC_TIME_%_G1_Old_Generation], Time(%), 0.0
[TOTAL_GCs], Count, 10
[TOTAL_GC_TIME], Time(ms), 35
[TOTAL_GC_TIME_%], Time(%), 0.06875552499754445
[CLEANUP], Operations, 10
[CLEANUP], AverageLatency(us), 239.9
[CLEANUP], MinLatency(us), 1
[CLEANUP], MaxLatency(us), 2373
[CLEANUP], 95thPercentileLatency(us), 2373
[CLEANUP], 99thPercentileLatency(us), 2373
[INSERT], Operations, 100000
[INSERT], AverageLatency(us), 4956.11445
[INSERT], MinLatency(us), 1539
[INSERT], MaxLatency(us), 406015
[INSERT], 95thPercentileLatency(us), 7627
[INSERT], 99thPercentileLatency(us), 14855
[INSERT], Return=OK, 100000

```

```ini
[OVERALL], RunTime(ms), 54111
[OVERALL], Throughput(ops/sec), 1848.053076084345
[TOTAL_GCS_G1_Young_Generation], Count, 10
[TOTAL_GC_TIME_G1_Young_Generation], Time(ms), 36
[TOTAL_GC_TIME_%_G1_Young_Generation], Time(%), 0.06652991073903643
[TOTAL_GCS_G1_Old_Generation], Count, 0
[TOTAL_GC_TIME_G1_Old_Generation], Time(ms), 0
[TOTAL_GC_TIME_%_G1_Old_Generation], Time(%), 0.0
[TOTAL_GCs], Count, 10
[TOTAL_GC_TIME], Time(ms), 36
[TOTAL_GC_TIME_%], Time(%), 0.06652991073903643
[CLEANUP], Operations, 10
[CLEANUP], AverageLatency(us), 331.3
[CLEANUP], MinLatency(us), 2
[CLEANUP], MaxLatency(us), 3265
[CLEANUP], 95thPercentileLatency(us), 3265
[CLEANUP], 99thPercentileLatency(us), 3265
[INSERT], Operations, 100000
[INSERT], AverageLatency(us), 5288.21389
[INSERT], MinLatency(us), 1618
[INSERT], MaxLatency(us), 447487
[INSERT], 95thPercentileLatency(us), 7723
[INSERT], 99thPercentileLatency(us), 11183
[INSERT], Return=OK, 100000

```

## 建立账户以及提权

> `use ycsb`<br>
> `db.createUser({user: 'ycsb_user', pwd: 'ycsb_999', roles: [{role: 'dbAdmin', db: 'ycsb'}]})`<br>
> `db.grantRolesToUser("ycsb_user", [{role: "readWrite", db: "ycsb"}, {role: "dbAdmin", db: "ycsb"}])`

## 注意事项

> **每一次执行前先清理之前的数据**

## 参考文献

* [YCSB GitHub](https://github.com/brianfrankcooper/YCSB)
* [YCSB数据库性能测试工具](https://www.jianshu.com/p/66937631bf0b)
* [mongodb ycsb](https://blog.51cto.com/u_16175475/7083624)