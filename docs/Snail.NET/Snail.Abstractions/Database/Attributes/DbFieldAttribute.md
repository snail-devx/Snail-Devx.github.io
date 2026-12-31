---
layout: default
title: DbFieldAttribute
parent: "Database / Attributes"
ancestor: Snail.Abstractions
nav_order: 2
---

> 源码 `src/Snail.Abstractions/Database/Attributes/DbFieldAttribute.cs` · 1 个公开类型 / 4 个公开成员 · [返回包目录](../../README.html)

---

## 类 `DbFieldAttribute`

> 命名空间 `Snail.Abstractions.Database.Attributes` · 定义于第 7 行

```csharp
public sealed class DbFieldAttribute : Attribute
```

特性标签：数据库表字段属性

### 属性

| 名称 | 签名 | 说明 |
| --- | --- | --- |
| `Name` | `public string? Name { get; init; }` | 数据库字段名；为空使用属性名 |
| `Type` | `public Type? Type { get; init; }` | 字段数据类型；为空使用属性类型 1、此值在不同类型数据库下支持情况不一样，慎用 |
| `Ignored` | `public bool Ignored { get; init; }` | 数据库映射时，是否忽略此字段 |
| `PK` | `public bool PK { get; init; }` | 是否是主键字段 |

---
