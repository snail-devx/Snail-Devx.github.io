---
layout: default
title: PostgresProvider
parent: Snail.PostgreSql
ancestor: Snail.PostgreSql
nav_order: 2
---

> 源码 `src/Snail.PostgreSql/PostgresProvider.cs` · 1 个公开类型 / 8 个公开成员 · [返回包目录](README.html)

---

## 类 `PostgresProvider`

> 命名空间 `Snail.PostgreSql` · 定义于第 18 行

```csharp
public class PostgresProvider : SqlProvider, IDbProvider
```

`IDbProvider`的PostgreSQL实现

1、强制【瞬时】生命周期，避免不同服务器之间操作实例问题，使用【Postgres】作为依赖注入key值

### 构造方法

| 名称 | 签名 | 说明 |
| --- | --- | --- |
| `PostgresProvider` | `public PostgresProvider(IDbServerOptions server) : base(server)` | 构造方法 |

**`PostgresProvider` 补充说明**

- `server`

### 属性

| 名称 | 签名 | 说明 |
| --- | --- | --- |
| `DbType` | `public override DbType DbType => DbType.Postgres` | 数据库类型 |
| `DbFactory` | `public override DbProviderFactory DbFactory => NpgsqlFactory.Instance` | 数据库工厂，用于构建不同类型数据库连接 |
| `KeywordLeftToken` | `public override string KeywordLeftToken => "\""` | 关键字左侧标记：用于解决sql关键字做表名、字段名时的问题 |
| `KeywordRightToken` | `public override string KeywordRightToken => "\""` | 关键字右侧标记：用于解决sql关键字做表名、字段名时的问题 |
| `ParameterToken` | `public override string ParameterToken => "@"` | 参数标记；防止sql注入时，参数化使用 |

### 方法

#### `BuildInFilter`

```csharp
public override string BuildInFilter<DbModel>(DbModelField field, object values, out IDictionary<string, object> param) where DbModel : class
```

构建In查询条件

- 类型参数 `DbModel`：数据库实体；需被`DbTableAttribute`特性标记
- `field`：要进行in查询的字段
- `values`：in查询值，这里涉及到类型不确定，强制为object，但实际值为`field`中类型值
- `param`：where条件参数化对象；key为参数名称，value为具体参数值

**返回**：不带Where关键字的条件过滤语句，示例：id= @id 或者 id in $ids;

#### `GetFilterBuilder`

```csharp
public override SqlFilterBuilder<DbModel> GetFilterBuilder<DbModel>() where DbModel : class
```

获取sql过滤条件构建器

---
