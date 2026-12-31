---
layout: default
title: DbFilterHelper
parent: "Database / Utils"
ancestor: Snail
nav_order: 1
---

> 源码 `src/Snail/Database/Utils/DbFilterHelper.cs` · 1 个公开类型 / 4 个公开成员 · [返回包目录](../../README.html)

---

## 类 `DbFilterHelper`

> 命名空间 `Snail.Database.Utils` · 定义于第 9 行

```csharp
public static class DbFilterHelper
```

数据库筛选条件助手类，负责对`Expression`查询条件做一些解析工作

### 方法

#### `GetLikeQueryValue`

```csharp
public static string? GetLikeQueryValue(MethodCallExpression methodExpress, out bool isIgnoreCase)
```

获取like查询值；分析出like 后面的值是什么

- `methodExpress`
- `isIgnoreCase`：out 参数；like查询时是否忽略大小写

#### `GetInQueryValues`

```csharp
public static object GetInQueryValues(MethodCallExpression methodExpress, out MemberExpression member)
```

获取in查询值；分析出in后面的数组值
举例：new List{T}(){}.Contains(item=>item.name)；分析出具体的list值
支持List和Array的Contains方法

- `methodExpress`
- `member`

#### `GetSkipValueFromLastSortKey`

```csharp
public static int GetSkipValueFromLastSortKey(string? lastSortKey)
```

从LastSortKey值中分析出skip数据值
1、mongodb等数据库，不能很好的支持ToResult逻辑；为了兼容ToResult接口，内部还是先使用Skip值

- `lastSortKey`

#### `GenerateLastSortKeyBySkipValue`

```csharp
public static string GenerateLastSortKeyBySkipValue(int preSkipValue, int pageCount)
```

基于查询结构生成LastSortKey值
1、mongodb等数据库，不能很好的支持ToResult逻辑；为了兼容ToResult接口，内部还是先使用Skip值

- `preSkipValue`：上一页的skip值；第一页传0
- `pageCount`：当前页查询出来的数据量

---
