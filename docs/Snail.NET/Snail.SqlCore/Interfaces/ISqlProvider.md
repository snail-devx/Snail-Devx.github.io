---
layout: default
title: ISqlProvider
parent: Interfaces
ancestor: Snail.SqlCore
nav_order: 1
---

> 源码 `src/Snail.SqlCore/Interfaces/ISqlProvider.cs` · 1 个公开类型 / 5 个公开成员 · [返回包目录](../README.html)

---

## 接口 `ISqlProvider`

> 命名空间 `Snail.SqlCore.Interfaces` · 定义于第 9 行

```csharp
public interface ISqlProvider : IDbProvider
```

关系型数据库提供程序

1、约束关系型数据库的一些基础信息，如数据库类型，关键字等

### 属性

| 名称 | 签名 | 说明 |
| --- | --- | --- |
| `DbType` | `public Abstractions.Database.Enumerations.DbType DbType { get; }` | 数据库类型 |
| `DbFactory` | `public DbProviderFactory DbFactory { get; }` | 数据库工厂，用于构建不同类型数据库连接 |
| `KeywordLeftToken` | `public string KeywordLeftToken { get; }` | 关键字左侧标记：用于解决sql关键字做表名、字段名时的问题 |
| `KeywordRightToken` | `public string KeywordRightToken { get; }` | 关键字右侧标记：用于解决sql关键字做表名、字段名时的问题 |
| `ParameterToken` | `public string ParameterToken { get; } }` | 参数标记；防止sql注入时，参数化使用 |

---
