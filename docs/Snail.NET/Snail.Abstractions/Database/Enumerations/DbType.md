---
layout: default
title: DbType
parent: "Database / Enumerations"
ancestor: Snail.Abstractions
nav_order: 3
---

> 源码 `src/Snail.Abstractions/Database/Enumerations/DbType.cs` · 1 个公开类型 / 6 个公开成员 · [返回包目录](../../README.html)

---

## 枚举 `DbType`

> 命名空间 `Snail.Abstractions.Database.Enumerations` · 定义于第 7 行

```csharp
public enum DbType
```

数据库类型枚举

**说明 / 注意事项**

和系统的`DbType`有冲突，区别一下

### 枚举值

| 名称 | 签名 | 说明 |
| --- | --- | --- |
| `MySql` | `MySql = 100` | MySql数据库 |
| `SqlServer` | `SqlServer = 101` | 微软SQLServer数据库 |
| `Oracle` | `Oracle = 102` | 甲骨文Oracle数据库 |
| `Postgres` | `Postgres = 103` | Postgres数据库 |
| `MongoDB` | `MongoDB = 200` | mongo数据库：nosql代表 |
| `ElasticSearch` | `ElasticSearch = 201` | ElasticSearch数据库 |

---
