---
layout: default
title: DbModelField
parent: "Database / DataModels"
ancestor: Snail.Abstractions
nav_order: 1
---

> 源码 `src/Snail.Abstractions/Database/DataModels/DbModelField.cs` · 1 个公开类型 / 4 个公开成员 · [返回包目录](../../README.html)

---

## 类 `DbModelField`

> 命名空间 `Snail.Abstractions.Database.DataModels` · 定义于第 6 行

```csharp
public sealed class DbModelField
```

数据库实体映射到数据的字段信息

### 属性

| 名称 | 签名 | 说明 |
| --- | --- | --- |
| `Name` | `public required string Name { init; get; }` | 数据库字段名 |
| `Property` | `public required PropertyInfo Property { init; get; }` | 字段对应数据库实体中的属性名 |
| `Type` | `public required Type Type { init; get; }` | 数据库字段类型 |
| `PK` | `public required bool PK { init; get; } }` | 是否是主键字段 |

---
