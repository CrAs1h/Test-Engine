### 协同开发，请务必遵守以下命名原则，统一规范，谢谢

#### 目标
```text
为了提高代码的可读性与扩展性，尽量使用Base类 + Python 方法去实现SQL的查询
避免使用纯SQL完成一个查询
```

#### 说明
```text
Base类，由创建脚本生成，根据每个数据库的当前表进行生成，如果有新增需要手动添加
Custom类，由开发人员自定义去创建方法，一般只有组合查询，统计查询，跨表，嵌套等复杂查询才需要自定义方法【不推荐使用】
```

#### 方法的命名：

| 类型           | 命名规则                           | 示例 | 返回数据   |
| ------------------ | ---------------------------------- | ---------- | ---------- |
| 基础类 | [query_] + [表名]              | query_life_member(*args, **kwargs)         | list       |
| 自定义类型 | [filter_] + [表名称] + [修饰关键词]    |   filter_life_third_taxis_member_addr(member_id)       | 自定义 |

#### 通用方法调用示例 1

```python
from model.db_order import OrderBase
order_result_list = OrderBase.query_life_order_order(
    type='estate_earnest',
    close_time='is not null',
    order_by='id desc',
    limit='1'
)
order_result = order_result_list[0]
```

#### 通用方法调用示例 2

```python
from model.db_third import ThirdBase
hotel_list = ThirdBase.query_life_third_hotels(
    create_at="<>''",
    order_by='rand()',
    limit='50'
)
```

#### 通用方法调用示例 3

```python
from model.db_order import OrderBase
order_result_list = OrderBase.query_life_order_order(
    member_id='>3'
)
order_result = order_result_list[0]
```





