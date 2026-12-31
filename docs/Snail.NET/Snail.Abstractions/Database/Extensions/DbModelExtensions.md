---
layout: default
title: DbModelExtensions
parent: "Database / Extensions"
ancestor: Snail.Abstractions
nav_order: 2
---

> 源码 `src/Snail.Abstractions/Database/Extensions/DbModelExtensions.cs` · 1 个公开类型 / 2 个公开成员 · [返回包目录](../../README.html)

---

## 类 `DbModelExtensions`

> 命名空间 `Snail.Abstractions.Database.Extensions` · 定义于第 9 行

```csharp
public static class DbModelExtensions
```

数据库实体扩展方法

### 方法

#### `GetFieldMap`

```csharp
public static IReadOnlyDictionary<string, DbModelField> GetFieldMap(this DbModelTable table)
```

获取字段信息字典

- `table`

**返回**：key为实体属性名称，value为对应的字段信息

#### `GetField`

```csharp
public static DbModelField? GetField(this DbModelTable table, string propertyName)
```

基于实体属性名获取字段信息

- `table`
- `propertyName`

---
