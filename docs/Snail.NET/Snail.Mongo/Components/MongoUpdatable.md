---
layout: default
title: MongoUpdatable
parent: Components
ancestor: Snail.Mongo
nav_order: 4
---

> 源码 `src/Snail.Mongo/Components/MongoUpdatable.cs` · 1 个公开类型 / 4 个公开成员 · [返回包目录](../README.html)

---

## 类 `MongoUpdatable`

> 命名空间 `Snail.Mongo.Components` · 定义于第 10 行

```csharp
public class MongoUpdatable<DbModel> : DbUpdatable<DbModel>, IDbUpdatable<DbModel> where DbModel : class
```

`IDbUpdatable{DbModel}`接口的Mongo实现

- 类型参数 `DbModel`：数据库实体；需被`DbTableAttribute`特性标记

### 构造方法

| 名称 | 签名 | 说明 |
| --- | --- | --- |
| `MongoUpdatable` | `public MongoUpdatable(IMongoCollection<DbModel> collection, MongoFilterBuilder<DbModel>? filterBuilder, string? routing) : base(routing)` | 默认无参构造方法 |

**`MongoUpdatable` 补充说明**

- `collection`：数据表
- `filterBuilder`：过滤条件构建器
- `routing`：路由

### 字段

| 名称 | 签名 | 说明 |
| --- | --- | --- |
| `DbCollection` | `protected readonly IMongoCollection<DbModel> DbCollection` | 数据库表对象 |
| `FilterBuilder` | `protected readonly MongoFilterBuilder<DbModel> FilterBuilder` | 过滤条件构建器 |

### 方法

#### `Update`

```csharp
public override async Task<long> Update()
```

执行更新操作

**说明 / 注意事项**

禁止无条件更新、禁止无更新字段

**返回**：更新数据条数

---
