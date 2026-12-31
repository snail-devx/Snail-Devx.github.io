---
layout: default
title: DbTableInfoProxy
parent: Components
ancestor: Snail.SqlCore
nav_order: 1
---

> 源码 `src/Snail.SqlCore/Components/DbTableInfoProxy.cs` · 1 个公开类型 / 6 个公开成员 · [返回包目录](../README.html)

---

## 类 `DbTableInfoProxy`

> 命名空间 `Snail.SqlCore.Components` · 定义于第 13 行

```csharp
public sealed class DbTableInfoProxy<DbModel> where DbModel : class
```

数据表信息代理

- 类型参数 `DbModel`：数据库实体；需被`DbTableAttribute`特性标记

### 属性

| 名称 | 签名 | 说明 |
| --- | --- | --- |
| `DbTableName` | `public required string DbTableName { init; get; }` | 数据表类型；已进行关键字处理 |
| `InsertSql` | `public required string InsertSql { init; get; }` | 默认的Insert语句 1、拼接`DbModel`所有属性字段，并进行关键字处理 |
| `SelectSql` | `public required string SelectSql { init; get; }` | 默认的Select语句 1、拼接`DbModel`所有属性字段，并进行关键字处理 |
| `DbFieldNameMap` | `public required IReadOnlyDictionary<string, string> DbFieldNameMap { init; get; }` | 数据库字段名称映射 1、Key为属性名称，Value为对应的数据库字段名 2、数据库字段名，已进行关键字处理 |

### 方法

#### `GetProxy`

```csharp
public static DbTableInfoProxy<DbModel> GetProxy(ISqlProvider provider)
```

获取代理对象

- `provider`

#### `GetDbFieldName`

```csharp
public string GetDbFieldName(string propertyName, string title)
```

获取数据库字段名称，已进行关键字处理

- `propertyName`
- `title`

---
