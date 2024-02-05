# Mongo 数据库的使用方法

## 调用方法

```python
from utils.database.mongo_control import MongoDB

mongo_db = MongoDB('superex', 'assets_statistics_day')
mongo_db.find_one({"test": 123})
```

## 查询表达式

| 语法   | 描述    | 数据类型                     |
|------|-------|--------------------------|
| $eq  | 等于    | {:}                      |
| $lt  | 小于    | {:{$lt:}}                |
| $lte | 小于或等于 | {:{$lte:}}               |
| $gt  | 大于	   | {:{$gt:}}                |
| $gte | 大于或等于 | {:{$gte:}}               |
| $ne  | 不等于   | {:{$ne:}}                |
| $or  | 或     | {$or:[{},{}]}            |
| $in  | 在范围内  | {age:{$in:[val1,val2]}}  |
| $nin | 不在范围内 | {age:{$nin:[val1,val2]}} |

## 示例

```doctest
#查找所有数据
db.集合名.find()

# 查找到所有匹配数据
db.集合名.find({条件文档})

# 只返回匹配的第一个数据
# 查询年龄大于16的记录
db.stu.find({age:{$gt:16}})

# 查询年龄大于18或者名字是xiaoming的记录
db.stu.find({$or:[{age:{$gt:18}},{name:"xiaoming"}]) 

# 使用$where后面写一个函数，返回满足条件的数据
db.stu.find({$where:function(){return this.age>20}})

# 用于读取指定数量的文档
db.集合名称.find().limit(NUMBER)

# 对查询结果排序（参数1升序，参数-1降序）
db.集合名称.find().sort({字段:1,...}) 

# 统计结果中的文档数
db.集合名称.find({条件}).count()

```

## 数据类型

```python
from bson.decimal128 import Decimal128

Decimal128("1.123456")
```

## 参考

- [Python怎么操作MongoDB数据库](https://www.php.cn/faq/550996.html)