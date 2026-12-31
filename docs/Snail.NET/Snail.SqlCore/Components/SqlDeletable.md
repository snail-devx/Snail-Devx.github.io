---
layout: default
title: SqlDeletable
parent: Components
ancestor: Snail.SqlCore
nav_order: 2
---

> 源码 `src/Snail.SqlCore/Components/SqlDeletable.cs` · 1 个公开类型 / 4 个公开成员 · [返回包目录](../README.html)

---

## 类 `SqlDeletable`

> 命名空间 `Snail.SqlCore.Components` · 定义于第 9 行

```csharp
public class SqlDeletable<DbModel> : DbDeletable<DbModel>, IDbDeletable<DbModel> where DbModel : class
```

`IDbDeletable{DbModel}`接口的关系型数据库实现

- 类型参数 `DbModel`：数据库实体；需被`DbTableAttribute`特性标记

### 构造方法

| 名称 | 签名 | 说明 |
| --- | --- | --- |
| `SqlDeletable` | `public SqlDeletable(SqlProvider provider, SqlFilterBuilder<DbModel> builder, string? routing) : base(routing)` | 构造方法 |

**`SqlDeletable` 补充说明**

- `provider`：数据库提供程序
- `builder`：过滤条件构建器
- `routing`：路由信息

### 字段

| 名称 | 签名 | 说明 |
| --- | --- | --- |
| `FilterBuilder` | `protected readonly SqlFilterBuilder<DbModel> FilterBuilder` | 过滤条件构建器 |
| `Provider` | `protected readonly SqlProvider Provider` | 数据库提供程序 |

### 方法

#### `Delete`

```csharp
public override async Task<long> Delete()
```

执行更新操作

**说明 / 注意事项**

禁止无条件更新、禁止无更新字段

**返回**：更新数据条数

---
