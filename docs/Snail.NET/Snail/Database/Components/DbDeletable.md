---
layout: default
title: DbDeletable
parent: "Database / Components"
ancestor: Snail
nav_order: 2
---

> 源码 `src/Snail/Database/Components/DbDeletable.cs` · 1 个公开类型 / 5 个公开成员 · [返回包目录](../../README.html)

---

## 类 `DbDeletable`

> 命名空间 `Snail.Database.Components` · 定义于第 11 行

```csharp
public abstract class DbDeletable<DbModel> : IDbDeletable<DbModel> where DbModel : class
```

`IDbDeletable{DbModel}`接口实现

- 类型参数 `DbModel`：数据库实体；需被`DbTableAttribute`特性标记

### 构造方法

| 名称 | 签名 | 说明 |
| --- | --- | --- |
| `DbDeletable` | `public DbDeletable(string? routing)` | 默认无参构造方法 |

**`DbDeletable` 补充说明**

- `routing`

### 字段

| 名称 | 签名 | 说明 |
| --- | --- | --- |
| `Routing` | `protected readonly string? Routing` | 路由分片 |
| `Filters` | `protected readonly List<Expression<Func<DbModel, bool>>> Filters = []` | 过滤条件 |

### 方法

#### `Where`

```csharp
IDbDeletable<DbModel> IDbDeletable<DbModel>.Where(Expression<Func<DbModel, bool>> predicate)
```

查询条件
1、多次调用时内部进行and合并

**说明 / 注意事项**

Where条件生效规则和`Where`保持一致

- `predicate`：where条件lambda表达式。lambda表达式目前不支持子文档、子表查询。示例:item=>item.Name=="Test"

**返回**：数据库查询对象，方便链式调用

#### `Delete`

```csharp
public abstract Task<long> Delete()
```

执行删除操作

**说明 / 注意事项**

禁止无条件删除

**返回**：删除数据条数

---
