# TEST ENGINE

---

## 待开发功能清单

### 说明

```text
以下待开发功能基于对比Git热门项目和当前项目的差异，以及对NovaX项目当前的定制化改造
```

### 支持更多 Python 的内置方法

```text
例如：对某个返回值进行切片、算法操作、字符串常用方法等
举例：${filed_name[:4]}
```

### 支持按照用例等级进行测试

```text
allureSeverity:[1,2,3,4,5]
```

### 测试模板加入MARK标记，方便后续直接使用,生成测试用例的时候直接带入
`希望每个测试用例都能标记一个mark`
```text
@pytest.mark.markname
```

### 断言功能可以让当前请求缓存的数据和数据库做断言

```yaml
  current_request_set_cache:
    # 1、response 从响应中提取内容  2、request从请求中提取内容
    - type: request
      jsonpath: $.data.tt2
      # 自定义的缓存名称
      name: ket_test
  currency:
    jsonpath: $.code
    type: ==
    value: $cache{ket_test}
    AssertType: SQL
```
### 通过 Swagger 直接导入测试用例
