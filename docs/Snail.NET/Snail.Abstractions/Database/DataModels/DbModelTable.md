---
layout: default
title: DbModelTable
parent: "Database / DataModels"
ancestor: Snail.Abstractions
nav_order: 2
---

> 源码 `src/Snail.Abstractions/Database/DataModels/DbModelTable.cs` · 1 个公开类型 / 5 个公开成员 · [返回包目录](../../README.html)

---

## 类 `DbModelTable`

> 命名空间 `Snail.Abstractions.Database.DataModels` · 定义于第 9 行

```csharp
public sealed class DbModelTable
```

数据库实体映射到数据库的表信息

1、用于存储数据库实体的表信息、字段信息等

### 属性

| 名称 | 签名 | 说明 |
| --- | --- | --- |
| `Type` | `public required Type Type { init; get; }` | 数据库实体类型 |
| `Name` | `public required string Name { init; get; }` | 数据表名称 |
| `Routing` | `public bool Routing { init; get; }` | 是否启用数据路由分片存储 1、为true时，实体必须实现`GetRouting`接口方法，且值不能为空 2、具体能否实现分片存储，还得看数据库和具体`IDbProvider`实现类是否是否支持 |
| `PKField` | `public required DbModelField PKField { init; get; }` | 主键字段；从`Fields`中读取出来，快捷使用 |
| `Fields` | `public required IReadOnlyCollection<DbModelField> Fields { init; get; }` | 数据库字段信息 |

---
