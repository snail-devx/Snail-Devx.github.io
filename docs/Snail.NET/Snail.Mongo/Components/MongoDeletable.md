---
layout: default
title: MongoDeletable
parent: Components
ancestor: Snail.Mongo
nav_order: 1
---

> 源码 `src/Snail.Mongo/Components/MongoDeletable.cs` · 1 个公开类型 / 4 个公开成员 · [返回包目录](../README.html)

---

## 类 `MongoDeletable`

> 命名空间 `Snail.Mongo.Components` · 定义于第 9 行

```csharp
public class MongoDeletable<DbModel> : DbDeletable<DbModel>, IDbDeletable<DbModel> where DbModel : class
```

`IDbDeletable{DbModel}`接口的Mongo实现

- 类型参数 `DbModel`：数据库实体；需被`DbTableAttribute`特性标记

### 构造方法

| 名称 | 签名 | 说明 |
| --- | --- | --- |
| `MongoDeletable` | `public MongoDeletable(IMongoCollection<DbModel> collection, MongoFilterBuilder<DbModel>? filterBuilder, string? routing) : base(routing)` | 默认无参构造方法 |

**`MongoDeletable` 补充说明**

- `collection`：数据表
- `filterBuilder`：过滤条件构建器
- `routing`：路由

### 字段

| 名称 | 签名 | 说明 |
| --- | --- | --- |
| `DbCollection` | `protected readonly IMongoCollection<DbModel> DbCollection` | 数据库表对象 |
| `FilterBuilder` | `protected readonly MongoFilterBuilder<DbModel> FilterBuilder` | 过滤条件构建器 |

### 方法

#### `Delete`

```csharp
public override async Task<long> Delete()
```

执行删除操作

**说明 / 注意事项**

禁止无条件删除

**返回**：删除数据条数

---
