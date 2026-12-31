---
layout: default
title: ElasticQueryable
parent: Components
ancestor: Snail.Elastic
nav_order: 3
---

> 源码 `src/Snail.Elastic/Components/ElasticQueryable.cs` · 1 个公开类型 / 11 个公开成员 · [返回包目录](../README.html)

---

## 类 `ElasticQueryable`

> 命名空间 `Snail.Elastic.Components` · 定义于第 14 行

```csharp
public class ElasticQueryable<DbModel> : DbQueryable<DbModel>, IDbQueryable<DbModel> where DbModel : class
```

`IDbQueryable{DbModel}`接口的Elastic实现

- 类型参数 `DbModel`：数据库实体；需被`DbTableAttribute`特性标记

### 构造方法

| 名称 | 签名 | 说明 |
| --- | --- | --- |
| `ElasticQueryable` | `public ElasticQueryable(ElasticProvider provider, ElasticFilterBuilder<DbModel>? builder, string? routing) : base(routing)` | 构造方法 |

**`ElasticQueryable` 补充说明**

- `provider`：运行器
- `builder`：过滤条件构建器；为null则使用默认的`ElasticFilterBuilder{DbModel}`
- `routing`：路由信息

### 字段

| 名称 | 签名 | 说明 |
| --- | --- | --- |
| `Provider` | `protected readonly ElasticProvider Provider` | Elasti运行器 |
| `FilterBuilder` | `protected readonly ElasticFilterBuilder<DbModel> FilterBuilder` | 过滤条件构建器 |

### 方法

#### `Count`

```csharp
public override async Task<long> Count()
```

符合Where条件的【所有数据】条数

**说明 / 注意事项**

仅使用Where条件做查询；Skip、Take、Order等失效

**返回**：符合条件的数据条数

#### `Any`

```csharp
public override async Task<bool> Any()
```

是否存在符合条件的数据

**说明 / 注意事项**

Where、Order、Take、Skip都生效

**返回**：存在返回true；否则返回false

#### `FirstOrDefault`

```csharp
public override async Task<DbModel?> FirstOrDefault()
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

#### `ToResult`

```csharp
public async override Task<DbQueryResult<DbModel>> ToResult()
```

获取符合筛选条件+分页的查询结果

1、支持LastSortKey逻辑

**说明 / 注意事项**

Where、Order、Take、Skip都生效

#### `BuildFilter`

```csharp
protected ElasticSearchModel BuildFilter()
```

构建Elastic查询过滤条件

1、仅使用`Where`方法传入条件构建

#### `BuildSearch`

```csharp
protected ElasticSearchModel BuildSearch(bool needSource = true)
```

构建搜索条件

- `needSource`：查询是否返回source值；如仅做聚合查询，则可以不用返回source以优化性能

#### `ToSearch`

```csharp
protected Task<ElasticSearchResult<DbModel>> ToSearch(bool needSelect = true, Action<ElasticSearchModel>? init = null, IList<string>? urlParams = null)
```

执行Search操作

- `needSelect`：是否需要进行字段选择；`Select`、`UnSelect{TField}`是否生效
- `init`：search查询条件初始化：在构建完成后，外部做特定初始化工作
- `urlParams`：url上附带的参数数组，格式 key=value

---
