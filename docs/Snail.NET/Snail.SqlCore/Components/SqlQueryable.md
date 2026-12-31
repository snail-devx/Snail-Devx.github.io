---
layout: default
title: SqlQueryable
parent: Components
ancestor: Snail.SqlCore
nav_order: 4
---

> 源码 `src/Snail.SqlCore/Components/SqlQueryable.cs` · 1 个公开类型 / 10 个公开成员 · [返回包目录](../README.html)

---

## 类 `SqlQueryable`

> 命名空间 `Snail.SqlCore.Components` · 定义于第 13 行

```csharp
public class SqlQueryable<DbModel> : DbQueryable<DbModel>, IDbQueryable<DbModel> where DbModel : class
```

`IDbQueryable{DbModel}`接口的关系型数据库实现

- 类型参数 `DbModel`：数据库实体；需被`DbTableAttribute`特性标记

### 构造方法

| 名称 | 签名 | 说明 |
| --- | --- | --- |
| `SqlQueryable` | `public SqlQueryable(PropertyInfo pkProperty, SqlProvider provider, SqlFilterBuilder<DbModel> builder, string? routing) : base(routing)` | 构造方法 |

**`SqlQueryable` 补充说明**

- `pkProperty`：主键属性
- `provider`：数据库提供程序
- `builder`：过滤条件构建器/>
- `routing`：路由信息

### 字段

| 名称 | 签名 | 说明 |
| --- | --- | --- |
| `PKProperty` | `protected readonly PropertyInfo PKProperty` | 主键属性 |
| `FilterBuilder` | `protected readonly SqlFilterBuilder<DbModel> FilterBuilder` | 过滤条件构建器 |
| `Provider` | `protected readonly SqlProvider Provider` | 数据库提供程序 |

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

#### `BuildQuery`

```csharp
protected string BuildQuery(SelectUsageType usageType, out IDictionary<string, object> param, out IList<KeyValuePair<string, bool>>? sorts, int? take = null, bool needSortField = false)
```

构建Select查询操作

- `usageType`：select的用户，字段数据选择、any数据判断，数据量、、、
- `param`：out参数：过滤条件中的参数化对象，key为参数名称、value为参数值
- `sorts`：out参数：整理之后的排序字段信息；key为属性名，value为升序还是降序
- `take`：需要取几条数据，为null则使用全局的`Take`值；满足first、any等特殊逻辑
- `needSortField`：是否需要返回排序字段值，在ToResult时，需传true；否则会导致lastsortkey出问题

**返回**：完整可执行的sql查询语句

---
