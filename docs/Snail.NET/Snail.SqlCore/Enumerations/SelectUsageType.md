---
layout: default
title: SelectUsageType
parent: Enumerations
ancestor: Snail.SqlCore
nav_order: 1
---

> 源码 `src/Snail.SqlCore/Enumerations/SelectUsageType.cs` · 1 个公开类型 / 3 个公开成员 · [返回包目录](../README.html)

---

## 枚举 `SelectUsageType`

> 命名空间 `Snail.SqlCore.Enumerations` · 定义于第 6 行

```csharp
public enum SelectUsageType
```

Sql的Select的用途类型

### 枚举值

| 名称 | 签名 | 说明 |
| --- | --- | --- |
| `Data` | `Data = 0` | 查询数据：select 字段名1,字段名2 |
| `Any` | `Any = 1` | 进行Any数据有值判断：select id字段名 |
| `Count` | `Count = 10` | 计算数量使用：select count(1) |

---
