---
layout: default
title: ElasticHelper
parent: Utils
ancestor: Snail.Elastic
nav_order: 1
---

> 源码 `src/Snail.Elastic/Utils/ElasticHelper.cs` · 1 个公开类型 / 21 个公开成员 · [返回包目录](../README.html)

---

## 类 `ElasticHelper`

> 命名空间 `Snail.Elastic.Utils` · 定义于第 16 行

```csharp
public static class ElasticHelper
```

ElasticSearch助手类

### 字段

| 名称 | 签名 | 说明 |
| --- | --- | --- |
| `PARAM_OnlySource` | `public const string PARAM_OnlySource = "filter_path=hits.hits._source"` | URL参数：仅需要Source字段值 |
| `MAX_Size` | `public const int MAX_Size = 10000` | 最大数据量 |

### 方法

#### `All`

```csharp
public static ElasticQueryModel All()
```

恒true；匹配所有数据

#### `None`

```csharp
public static ElasticQueryModel None()
```

恒false；匹配空数据

#### `Exists`

```csharp
public static ElasticQueryModel Exists(string field, bool exists = true)
```

字段存在性查询

- `field`
- `exists`：true，字段存在；false，字段不存在

#### `Eq`

```csharp
public static ElasticQueryModel Eq(string field, string value)
```

等于

- `field`：字段名
- `value`：字段值；外部做好null判断处理

#### `Eq`

```csharp
public static ElasticQueryModel Eq(string field, int value)
```

等于

- `field`：字段名
- `value`：字段值

#### `Ne`

```csharp
public static ElasticQueryModel Ne(string field, string value)
```

不等于

- `field`：字段名
- `value`：字段值；外部做好null判断处理

#### `Ne`

```csharp
public static ElasticQueryModel Ne(string field, int value)
```

不等于

- `field`：字段名
- `value`：字段值

#### `Gt`

```csharp
public static ElasticQueryModel Gt(string field, string value)
```

大于

- `field`：字段名
- `value`：字段值；外部做好null判断处理

#### `Gte`

```csharp
public static ElasticQueryModel Gte(string field, string value)
```

大于等于

- `field`：字段名
- `value`：字段值；外部做好null判断处理

#### `Lt`

```csharp
public static ElasticQueryModel Lt(string field, string value)
```

小于

- `field`：字段名
- `value`：字段值；外部做好null判断处理

#### `Lte`

```csharp
public static ElasticQueryModel Lte(string field, string value)
```

小于等于

- `field`：字段名
- `value`：字段值；外部做好null判断处理

#### `In`

```csharp
public static ElasticQueryModel In(string field, List<string> values)
```

in

- `field`：字段名
- `values`：字段值；外部做好null判断处理

#### `In`

```csharp
public static ElasticQueryModel In(string field, string[] values)
```

in

- `field`：字段名
- `values`：字段值；外部做好null判断处理

#### `Nin`

```csharp
public static ElasticQueryModel Nin(string field, List<string> values)
```

not in

- `field`：字段名
- `values`：字段值；外部做好null判断处理

#### `Nin`

```csharp
public static ElasticQueryModel Nin(string field, string[] values)
```

not in

- `field`：字段名
- `values`：字段值；外部做好null判断处理

#### `Like`

```csharp
public static ElasticQueryModel Like(string field, string value, bool ignoreCase)
```

like

- `field`：字段名
- `value`：字段值；外部做好null判断处理；做好正则关键字转义
- `ignoreCase`：是否忽略大小写

#### `Nlike`

```csharp
public static ElasticQueryModel Nlike(string field, string value, bool ignoreCase)
```

not like

- `field`：字段名
- `value`：字段值；外部做好null判断处理；做好正则关键字转义
- `ignoreCase`：是否忽略大小写

#### `BuildAction`

```csharp
public static string BuildAction(in string tableName, in string action, in string? routing, IList<string>? urlParams = null)
```

构建Elastic操作

- `tableName`：表名：es索引名；若不指定则全库操作，有安全隐患；会强制小写
- `action`：要执行的操作名；不可为空；
- `routing`：路由名；为null则不在API上追加 routing={routing}参数
- `urlParams`：url上附带的参数数组，格式 key=value

**返回**：构建好的操作api地址

#### `PostString`

```csharp
public static async Task<string?> PostString(string title, DbServerDescriptor dbServer, string api, string post, ILogger logger, bool logPost = true, bool logResult = true)
```

执行Post发送字符串数据；内部会记录post和response数据

- `title`：操作标题，用作日志标题
- `dbServer`：数据库服务器
- `api`：api地址
- `post`：post数据
- `logger`：日志记录器
- `logPost`：是否记录post数据；若post数据量特别大，则考虑false；否则影响性能
- `logResult`：是否记录结果日志；若结果数据量特别大，则考虑false；否则影响性能

**返回**：post请求结果

---
