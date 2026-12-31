---
layout: default
title: DbTableAttribute
parent: "Database / Attributes"
ancestor: Snail.Abstractions
nav_order: 4
---

> 源码 `src/Snail.Abstractions/Database/Attributes/DbTableAttribute.cs` · 1 个公开类型 / 2 个公开成员 · [返回包目录](../../README.html)

---

## 类 `DbTableAttribute`

> 命名空间 `Snail.Abstractions.Database.Attributes` · 定义于第 9 行

```csharp
public sealed class DbTableAttribute : Attribute
```

特性标签：数据库表属性

### 属性

| 名称 | 签名 | 说明 |
| --- | --- | --- |
| `Name` | `public string? Name { get; init; }` | 数据表名称；为空时使用实体名 |
| `Routing` | `public bool Routing { init; get; } }` | 是否启用数据路由分片存储 1、为true时，实体必须实现`GetRouting`接口方法，且值不能为空 2、具体能否实现分片存储，还得看数据库和具体`IDbProvider`实现类是否是否支持 |

**`Name` 补充说明**

**说明 / 注意事项**

配合内部整理

---
