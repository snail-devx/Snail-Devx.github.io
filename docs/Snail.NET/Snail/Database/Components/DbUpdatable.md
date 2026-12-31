---
layout: default
title: DbUpdatable
parent: "Database / Components"
ancestor: Snail
nav_order: 9
---

> 源码 `src/Snail/Database/Components/DbUpdatable.cs` · 1 个公开类型 / 8 个公开成员 · [返回包目录](../../README.html)

---

## 类 `DbUpdatable`

> 命名空间 `Snail.Database.Components` · 定义于第 12 行

```csharp
public abstract class DbUpdatable<DbModel> : IDbUpdatable<DbModel> where DbModel : class
```

`IDbUpdatable{DbModel}`接口实现

- 类型参数 `DbModel`：数据库实体；需被`DbTableAttribute`特性标记

### 构造方法

| 名称 | 签名 | 说明 |
| --- | --- | --- |
| `DbUpdatable` | `public DbUpdatable(string? routing)` | 构造方法 |

**`DbUpdatable` 补充说明**

- `routing`

### 字段

| 名称 | 签名 | 说明 |
| --- | --- | --- |
| `Routing` | `protected readonly string? Routing` | 路由分片 |
| `Filters` | `protected readonly List<Expression<Func<DbModel, bool>>> Filters = []` | 过滤条件 |
| `Updates` | `protected readonly Dictionary<string, object?> Updates = []` | 更新时更新相关；key为属性名称，value为更新值 |

### 方法

#### `Where`

```csharp
IDbUpdatable<DbModel> IDbUpdatable<DbModel>.Where(Expression<Func<DbModel, bool>> predicate)
```

查询条件

1、多次调用时内部进行and合并

**说明 / 注意事项**

Where条件生效规则和`Where`保持一致

- `predicate`：where条件lambda表达式。lambda表达式目前不支持子文档、子表查询。示例:item=>item.Name=="Test"

**返回**：数据库查询对象，方便链式调用

#### `Set`

```csharp
IDbUpdatable<DbModel> IDbUpdatable<DbModel>.Set<TField>(Expression<Func<DbModel, TField>> fieldLambda, TField value)
```

设置字段值

1、多次调用按顺序合并

2、仅针对更新操作生效

- 类型参数 `TField`：返回字段类型
- `fieldLambda`：字段lambda表达式。示例:item=>item.Name。不支持非成员字段
- `value`：字段值

**返回**：数据库查询对象，方便链式调用

#### `Set`

```csharp
IDbUpdatable<DbModel> IDbUpdatable<DbModel>.Set(IDictionary<string, object?> data)
```

批量设置字段值

1、多次调用按顺序合并

2、仅针对更新操作生效

- `data`：字段值字典。key为DbModel属性名，vlaue为字段值

**返回**：数据库查询对象，方便链式调用

#### `Update`

```csharp
public abstract Task<long> Update()
```

执行更新操作

**说明 / 注意事项**

禁止无条件更新、禁止无更新字段

**返回**：更新数据条数

---
