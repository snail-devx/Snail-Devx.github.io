---
layout: default
title: DbQueryableExtensions
parent: "Database / Extensions"
ancestor: Snail.Abstractions
nav_order: 4
---

> 源码 `src/Snail.Abstractions/Database/Extensions/DbQueryableExtensions.cs` · 1 个公开类型 / 3 个公开成员 · [返回包目录](../../README.html)

---

## 类 `DbQueryableExtensions`

> 命名空间 `Snail.Abstractions.Database.Extensions` · 定义于第 9 行

```csharp
public static class DbQueryableExtensions
```

`IDbQueryable{DbModel}`扩展方法

### 方法

#### `Count`

```csharp
public static Task<long> Count<DbModel>(this IDbQueryable<DbModel> query, Expression<Func<DbModel, bool>> predicate) where DbModel : class
```

符合条件的数据条数

- 类型参数 `DbModel`
- `query`：数据库查询接口
- `predicate`：where条件lambda表达式。lambda表达式目前不支持子文档、子表查询。示例:item=>item.Name=="Test"

#### `Any`

```csharp
public static Task<bool> Any<DbModel>(this IDbQueryable<DbModel> query, Expression<Func<DbModel, bool>> predicate) where DbModel : class
```

是否存在符合条件的数据

- 类型参数 `DbModel`
- `query`：数据库查询接口
- `predicate`：where条件lambda表达式。lambda表达式目前不支持子文档、子表查询。示例:item=>item.Name=="Test"

**返回**：存在返回true；否则返回false

#### `FirstOrDefault`

```csharp
public static Task<DbModel?> FirstOrDefault<DbModel>(this IDbQueryable<DbModel> query, Expression<Func<DbModel, bool>> predicate) where DbModel : class
```

获取符合条件的第一条数据

- 类型参数 `DbModel`
- `query`：数据库查询接口
- `predicate`：where条件lambda表达式。lambda表达式目前不支持子文档、子表查询。示例:item=>item.Name=="Test"

---
