# _*_ coding: utf-8 _*_
# Time:     2023/9/6 18:59
# Author:   Otter.Lin
# Describe:
import pymongo


class MongoDB:
    def __init__(self):
        self.conn = pymongo.MongoClient('mongodb://root:TS_mongo245@192.168.10.245:27017/ycsb')
        print(self.conn)
        self.database = self.conn.get_database('superex_finance')
        collection = self.database.get_collection('flexibleMinuteLog')
        print(collection)

    def set_data(self):
        pass


if __name__ == '__main__':
    m = MongoDB()
    m.set_data()

    # ycsb run mongodb -threads 1 -P workloads/workloada -p mongodb.url=mongodb://root:TS_mongo245@192.168.10.245:27017/testdata -s >data
    # mongodb.url=mongodb://root:TS_mongo245@192.168.10.245:27017
    """
    1）workloada：读写均衡型，50%/50%，Reads/Writes
2）workloadb：读多写少型，95%/5%，Reads/Writes
3）workloadc：只读型，100%，Reads
4）workloadd：读最近写入记录型，95%/5%，Reads/insert
5）workloade：扫描小区间型，95%/5%，scan/insert
6）workloadf：读写入记录均衡型，50%/50%，Reads/insert

    """
    # ycsb load mongodb -s -P workloads/workloada -p mongodb.url=mongodb://ycsb_user:ycsb_999@192.168.10.245:27017/ycsb -p recordcount=100 -p operationcount=100
    # db.grantRolesToUser("ycsb_user", [{role: "readWrite", db: "ycsb"}, {role: "dbAdmin", db: "ycsb"}])
    # db.createUser({user: 'ycsb_user', pwd: 'ycsb_999', roles: [{role: 'dbAdmin', db: 'ycsb'}]})
