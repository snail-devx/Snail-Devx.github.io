---
layout: default
title: ElasticDeletable
parent: Components
ancestor: Snail.Elastic
nav_order: 1
---

> 源码 `src/Snail.Elastic/Components/ElasticDeletable.cs` · 1 个公开类型 / 4 个公开成员 · [返回包目录](../README.html)

---

## 类 `ElasticDeletable`

> 命名空间 `Snail.Elastic.Components` · 定义于第 10 行

```csharp
public class ElasticDeletable<DbModel> : DbDeletable<DbModel>, IDbDeletable<DbModel> where DbModel : class
```

`IDbDeletable{DbModel}`接口的Elastic实现

- 类型参数 `DbModel`：数据库实体；需被`DbTableAttribute`特性标记

### 构造方法

| 名称 | 签名 | 说明 |
| --- | --- | --- |
| `ElasticDeletable` | `public ElasticDeletable(ElasticProvider provider, ElasticFilterBuilder<DbModel>? builder, string? routing) : base(routing)` | 构造方法 |

**`ElasticDeletable` 补充说明**

- `provider`：数据库访问提供程序
- `builder`：过滤条件构建器；为null则使用默认的`ElasticFilterBuilder{DbModel}`
- `routing`：路由信息

### 字段

| 名称 | 签名 | 说明 |
| --- | --- | --- |
| `Provider` | `protected readonly ElasticProvider Provider` | 数据库访问提供程序 |
| `FilterBuilder` | `protected readonly ElasticFilterBuilder<DbModel> FilterBuilder` | 过滤条件构建器 |

### 方法

#### `Delete`

```csharp
public async override Task<long> Delete()
```

执行删除操作

**说明 / 注意事项**

禁止无条件删除

**返回**：删除数据条数

---
