---
layout: default
title: MongoQueryable
parent: Components
ancestor: Snail.Mongo
nav_order: 3
---

> 源码 `src/Snail.Mongo/Components/MongoQueryable.cs` · 1 个公开类型 / 9 个公开成员 · [返回包目录](../README.html)

---

## 类 `MongoQueryable`

> 命名空间 `Snail.Mongo.Components` · 定义于第 11 行

```csharp
public class MongoQueryable<DbModel> : DbQueryable<DbModel>, IDbQueryable<DbModel> where DbModel : class
```

`IDbQueryable{DbModel}`接口的Mongo实现

- 类型参数 `DbModel`：数据库实体；需被`DbTableAttribute`特性标记

### 构造方法

| 名称 | 签名 | 说明 |
| --- | --- | --- |
| `MongoQueryable` | `public MongoQueryable(IMongoCollection<DbModel> collection, MongoFilterBuilder<DbModel>? filterBuilder, string? routing) : base(routing)` | 默认无参构造方法 |

**`MongoQueryable` 补充说明**

- `collection`：数据表
- `filterBuilder`：过滤条件构建器
- `routing`：路由

### 字段

| 名称 | 签名 | 说明 |
| --- | --- | --- |
| `DbCollection` | `protected readonly IMongoCollection<DbModel> DbCollection` | 数据库表对象 |
| `FilterBuilder` | `protected readonly MongoFilterBuilder<DbModel> FilterBuilder` | 过滤条件构建器 |

### 方法

#### `Count`

```csharp
public override Task<long> Count()
```

符合Where条件的【所有数据】条数

**说明 / 注意事项**

仅使用Where条件做查询；Skip、Take、Order等失效

**返回**：符合条件的数据条数

#### `Any`

```csharp
public override Task<bool> Any()
```

是否存在符合条件的数据

**说明 / 注意事项**

Where、Order、Take、Skip都生效

**返回**：存在返回true；否则返回false

#### `FirstOrDefault`

```csharp
public override Task<DbModel?> FirstOrDefault()
```

获取符合条件的第一条数据；

**说明 / 注意事项**

Where、Order、Take、Skip都生效

**返回**：数据实体；无则返回默认值

#### `ToList`

```csharp
public override async Task<IList<DbModel>> ToList()
```

获取符合筛选条件+分页的所有数据

1、禁止无条件查询

**说明 / 注意事项**

Where、Order、Take、Skip都生效

**返回**：数据库实体集合

#### `BuildFilter`

```csharp
protected FilterDefinition<DbModel> BuildFilter() => FilterBuilder.BuildFilter(Filters)
```

基于【Where】条件构建查询条件

#### `BuildFindFluent`

```csharp
protected IFindFluent<DbModel, DbModel> BuildFindFluent(bool needProject, out List<KeyValuePair<string, bool>> sorts, bool needSortField = false)
```

构建查询对象：find+order+limit+Project

- `needProject`：是否需要进行字段裁剪处理
- `sorts`：out参数：把分析出来的排序情况返回给外部使用；String为字段名，value为升序/降序
- `needSortField`：是否需要返回排序字段值，在ToResult时，需传true；否则会导致lastsortkey出问题

---
