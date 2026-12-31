---
layout: default
title: MySqlProvider
parent: Snail.MySql
ancestor: Snail.MySql
nav_order: 1
---

> 源码 `src/Snail.MySql/MySqlProvider.cs` · 1 个公开类型 / 6 个公开成员 · [返回包目录](README.html)

---

## 类 `MySqlProvider`

> 命名空间 `Snail.MySql` · 定义于第 14 行

```csharp
public class MySqlProvider : SqlProvider, IDbProvider
```

`IDbProvider`的MySql实现

1、强制【瞬时】生命周期，避免不同服务器之间操作实例问题，使用【MySql】作为依赖注入key值

### 构造方法

| 名称 | 签名 | 说明 |
| --- | --- | --- |
| `MySqlProvider` | `public MySqlProvider(IDbServerOptions server) : base(server)` | 构造方法 |

**`MySqlProvider` 补充说明**

- `server`

### 属性

| 名称 | 签名 | 说明 |
| --- | --- | --- |
| `DbType` | `public override DbType DbType => DbType.MySql` | 数据库类型 |
| `DbFactory` | `public override DbProviderFactory DbFactory => MySqlClientFactory.Instance` | 数据库工厂，用于构建不同类型数据库连接 |
| `KeywordLeftToken` | `public override string KeywordLeftToken => "`"` | 关键字左侧标记：用于解决sql关键字做表名、字段名时的问题 |
| `KeywordRightToken` | `public override string KeywordRightToken => "`"` | 关键字右侧标记：用于解决sql关键字做表名、字段名时的问题 |
| `ParameterToken` | `public override string ParameterToken => "?"` | 参数标记；防止sql注入时，参数化使用 |

---
