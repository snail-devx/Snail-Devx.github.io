---
layout: default
title: DbQueryResult
parent: "Database / DataModels"
ancestor: Snail.Abstractions
nav_order: 3
---

> 源码 `src/Snail.Abstractions/Database/DataModels/DbQueryResult.cs` · 1 个公开类型 / 5 个公开成员 · [返回包目录](../../README.html)

---

## 类 `DbQueryResult`

> 命名空间 `Snail.Abstractions.Database.DataModels` · 定义于第 9 行

```csharp
public sealed class DbQueryResult<DbModel> where DbModel : class
```

数据库查询结果

- 类型参数 `DbModel`：数据库实体；需被`DbTableAttribute`特性标记

### 构造方法

| 名称 | 签名 | 说明 |
| --- | --- | --- |
| `DbQueryResult` | `public DbQueryResult() : this(datas: null)` | 无参构造方法 |
| `DbQueryResult` | `public DbQueryResult(DbModel[]? datas)` | 构造方法 1、`datas`赋值给`Datas` 2、`Page`自动基于`Datas`赋值 |

**`DbQueryResult` 补充说明**

- `datas`：结果数据值

### 属性

| 名称 | 签名 | 说明 |
| --- | --- | --- |
| `Page` | `public int? Page { set; get; }` | 当前页数据 |
| `LastSortKey` | `public string? LastSortKey { set; get; }` | 最新的排序Key值 1、滚动获取下一页时，把上一页的最后一条数据排序Key回传回来 2、解决from+size分页效率问题，且ES中from+size默认不能大于1w |
| `Datas` | `public DbModel[] Datas { set; get; }` | 查询出来的数据集合 |

---
