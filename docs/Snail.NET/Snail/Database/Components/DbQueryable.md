---
layout: default
title: DbQueryable
parent: "Database / Components"
ancestor: Snail
nav_order: 8
---

> 源码 `src/Snail/Database/Components/DbQueryable.cs` · 1 个公开类型 / 23 个公开成员 · [返回包目录](../../README.html)

---

## 类 `DbQueryable`

> 命名空间 `Snail.Database.Components` · 定义于第 14 行

```csharp
public abstract class DbQueryable<DbModel> : IDbQueryable<DbModel> where DbModel : class
```

数据库查询接口基类

1、将可查询接口中的查询条件部分，做集中实现

- 类型参数 `DbModel`：数据库实体；需被`DbTableAttribute`特性标记

### 构造方法

| 名称 | 签名 | 说明 |
| --- | --- | --- |
| `DbQueryable` | `public DbQueryable(string? routing)` | 默认无参构造方法 |

**`DbQueryable` 补充说明**

- `routing`

### 属性

| 名称 | 签名 | 说明 |
| --- | --- | --- |
| `Skip` | `protected int? Skip { private set; get; }` | 分页时忽略的数据量 |
| `LastSortKey` | `protected string? LastSortKey { private set; get; }` | 上一页最新的排序Key值；和skip互斥 |
| `Take` | `protected int? Take { private set; get; }` | 分页时取多少条数据 |

**`LastSortKey` 补充说明**

**说明 / 注意事项**

由上一次数据库查询生成；此字符串经过Base64编码。`LastSortKey`

### 字段

| 名称 | 签名 | 说明 |
| --- | --- | --- |
| `Proxy` | `protected static readonly DbModelProxy Proxy = DbModelProxy.GetProxy<DbModel>()` | 数据库实体代理 |
| `Routing` | `protected readonly string? Routing` | 路由分片 |
| `Filters` | `protected readonly List<Expression<Func<DbModel, bool>>> Filters = []` | 过滤条件 |
| `Orders` | `protected readonly List<KeyValuePair<string, bool>> Orders = []` | 字段排序条件；key为字段名，value为排序规则，升序还是降序 |
| `Selects` | `protected readonly List<string> Selects = []` | 查询时，返回的字段信息；空表示返回所有字段 |

### 方法

#### `Where`

```csharp
IDbQueryable<DbModel> IDbQueryable<DbModel>.Where(Expression<Func<DbModel, bool>> predicate)
```

查询条件

1、多次调用时内部进行and合并

2、Where条件使用备注：

⚠️ 不同数据库之间的 > >= = != <<=、in、like查询规则统一，但和数据库原生语法可能有差异；

⚠️ 若数据库自身默认忽略字段值大小写，则Where条件中指定无效，此差异无法屏蔽

⚠️ 约束：无效字段（值为null，或者字段不存在）；有效字段（值非null）

3、Where条件具体规则如下：

----- 【值比较】大于、小于、等于、大于等于、小于等于、不等于】-------------------

👉 ==  ：为null时，【无效字段】数据；非null时，【有效字段】正常比较

👉 !=  ：为null时，所有【有效字段】数据；非null时，【有效字段】且不等、或者【无效字段】

👉 >   ：为null时，恒false，不会命中任何数据；非null时，【有效字段】正常比较

👉 >=  ：为null时，恒false，不会命中任何数据；非null时，【有效字段】正常比较

👉 < ：为null时，恒false，不会命中任何数据；非null时，【有效字段】且小于

👉 <= ：为null时，恒false，不会命中任何数据；非null时，【有效字段】且小于等于

----- 【in查询】new List{T}.Contains(item=>item.Name)、new String[]{}.Contains(item=>item.Name)  -------------------

👉 in []：恒false，不会命中任何数据

👉 not in []：恒true，命中所有数据

👉 in [null]：等效 =null

👉 not in [null]：等效 !=null

👉 in [null,...有效值]：=null 或者in有效值

👉 not in [in,...有效值]：!=null 且 not in有效值

👉 in [...有效值]：in有效值

👉 not in [...有效值]：=null 或 not in 有效值

----- 【like查询】"".Contains(item=>item.Name);item=>item.Name.StartWith；item=>item.Name.EndWith-------------------

👉 like null ：恒false；不会命中任何数据

👉 not like null：恒false；不会命中任何数据

👉 like ''：非null的所有数据

👉 not like ''：为null的所有数据

👉 like '1'：包含1的所有数据

👉 not like '1'：为null、或者不包含1的所有数据

- `predicate`：where条件lambda表达式。lambda表达式目前不支持子文档、子表查询。示例:item=>item.Name=="Test"

**返回**：数据库查询对象，方便链式调用

#### `OrderBy`

```csharp
IDbQueryable<DbModel> IDbQueryable<DbModel>.OrderBy<TField>(Expression<Func<DbModel, TField>> fieldLambda)
```

数据升序

1、多次调用按顺序合并

- 类型参数 `TField`：排序字段类型
- `fieldLambda`：排序字段lambda表达式。示例:item=>item.Name。不支持非成员字段

**返回**：数据库查询对象，方便链式调用

#### `OrderByDescending`

```csharp
IDbQueryable<DbModel> IDbQueryable<DbModel>.OrderByDescending<TField>(Expression<Func<DbModel, TField>> fieldLambda)
```

数据降序

1、多次调用按顺序合并

- 类型参数 `TField`：排序字段类型
- `fieldLambda`：排序字段lambda表达式。示例:item=>item.Name。不支持非成员字段

**返回**：数据库查询对象，方便链式调用

#### `Select`

```csharp
IDbQueryable<DbModel> IDbQueryable<DbModel>.Select<TField>(Expression<Func<DbModel, TField>> fieldLambda)
```

查询时，返回的字段信息

1、多次调用按顺序合并

2、不调用此方法，则默认返回所有字段

**说明 / 注意事项**

目前先支持属性字段，后续考虑select直接转成其他对象

- 类型参数 `TField`：返回字段类型
- `fieldLambda`：返回字段lambda表达式。示例:item=>item.Name。不支持非成员字段

**返回**：数据库查询对象，方便链式调用

#### `UnSelect`

```csharp
IDbQueryable<DbModel> IDbQueryable<DbModel>.UnSelect<TField>(Expression<Func<DbModel, TField>> fieldLambda)
```

查询时，不返回的字段信息

1、多次调用按顺序合并

2、不调用此方法，则默认返回所有字段

3、若设置成了全部字段都不返回，则默认返回所有字段

- 类型参数 `TField`
- `fieldLambda`

#### `Skip`

```csharp
IDbQueryable<DbModel> IDbQueryable<DbModel>.Skip(int skip)
```

分页时忽略的数据量

1、多次调用以最后一次调用为准

- `skip`：分页忽略的数据量

**返回**：数据库查询对象，方便链式调用

#### `Skip`

```csharp
IDbQueryable<DbModel> IDbQueryable<DbModel>.Skip(string lastSortKey)
```

分页时，上一条数据的排序Key

1、解决skip传入数值大时，查询性能慢的问题

2、多次传入，以最后一次为准；skip数值互斥

- `lastSortKey`

#### `Take`

```csharp
IDbQueryable<DbModel> IDbQueryable<DbModel>.Take(int count)
```

分页时取多少条数据

1、多次调用以最后一次调用为准

- `count`：当前页取的数据条数

**返回**：数据库查询对象，方便链式调用

#### `Count`

```csharp
public abstract Task<long> Count()
```

符合Where条件的【所有数据】条数

**说明 / 注意事项**

仅使用Where条件做查询；Skip、Take、Order等失效

**返回**：符合条件的数据条数

#### `Any`

```csharp
public abstract Task<bool> Any()
```

是否存在符合条件的数据

**说明 / 注意事项**

Where、Order、Take、Skip都生效

**返回**：存在返回true；否则返回false

#### `FirstOrDefault`

```csharp
public abstract Task<DbModel?> FirstOrDefault()
```

获取符合条件的第一条数据；

**说明 / 注意事项**

Where、Order、Take、Skip都生效

**返回**：数据实体；无则返回默认值

#### `ToList`

```csharp
public abstract Task<IList<DbModel>> ToList()
```

获取符合筛选条件+分页的所有数据

1、禁止无条件查询

**说明 / 注意事项**

Where、Order、Take、Skip都生效

**返回**：数据库实体集合

#### `ToResult`

```csharp
public abstract Task<DbQueryResult<DbModel>> ToResult()
```

获取符合筛选条件+分页的查询结果

1、支持LastSortKey逻辑

**说明 / 注意事项**

Where、Order、Take、Skip都生效

#### `GetSorts`

```csharp
protected List<KeyValuePair<string, bool>> GetSorts(string? forceSortFieldName = null)
```

获取排序信息

- `forceSortFieldName`：强制排序的C#字段名；若传入了，但未使用，则基于【升序】补偿

**返回**：kv集合，key为属性名称

---
