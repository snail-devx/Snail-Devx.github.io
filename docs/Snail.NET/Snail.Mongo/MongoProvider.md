---
layout: default
title: MongoProvider
parent: Snail.Mongo
ancestor: Snail.Mongo
nav_order: 3
---

> 源码 `src/Snail.Mongo/MongoProvider.cs` · 1 个公开类型 / 12 个公开成员 · [返回包目录](README.html)

---

## 类 `MongoProvider`

> 命名空间 `Snail.Mongo` · 定义于第 16 行

```csharp
public class MongoProvider : DbProvider, IDbProvider
```

`IDbProvider`的MongoDB实现

1、强制【瞬时】生命周期，避免不同服务器之间操作实例问题，使用【MongoDB】作为依赖注入key值

### 构造方法

| 名称 | 签名 | 说明 |
| --- | --- | --- |
| `MongoProvider` | `public MongoProvider(IDbServerOptions server) : base(server)` | 构造方法 |

**`MongoProvider` 补充说明**

- `server`：数据库服务器配置选项

### 方法

#### `Insert`

```csharp
async Task<bool> IDbProvider.Insert<DbModel>(params IList<DbModel> models) where DbModel : class
```

插入数据

- 类型参数 `DbModel`：数据库实体；需被`DbTableAttribute`特性标记
- `models`：数据对象集合；可变参数，至少传入一个

#### `Save`

```csharp
async Task<bool> IDbProvider.Save<DbModel>(params IList<DbModel> models) where DbModel : class
```

保存数据：存在覆盖，不存在插入

注意事项：数据库实现时是先删除后插入

- 类型参数 `DbModel`：数据库实体；需被`DbTableAttribute`特性标记
- `models`：要保存的数据实体对象集合

**返回**：保存成功返回true；否则返回false

#### `Load`

```csharp
async Task<IList<DbModel>> IDbProvider.Load<DbModel, IdType>(IList<IdType> ids)
```

基于主键id值加载数据，此接口仅支持单主键

**说明 / 注意事项**

1、不支持指定数据分片路由；若需要，请使用`AsQueryable`方法

- 类型参数 `DbModel`：数据库实体；需被`DbTableAttribute`特性标记
- 类型参数 `IdType`：主键的数据类型，确保和数据实体标记的主键字段类型一致
- `ids`：要加载的数据主键id值集合

**返回**：数据实体集合

#### `Update`

```csharp
async Task<long> IDbProvider.Update<DbModel, IdType>(IList<IdType> ids, IDictionary<string, object?> updates)
```

基于主键id值更新数据，此接口仅支持单主键

**说明 / 注意事项**

不支持指定数据分片路由；若需要，请使用`AsUpdatable`方法

- 类型参数 `DbModel`：数据库实体；需被`DbTableAttribute`特性标记
- 类型参数 `IdType`：主键的数据类型，确保和数据实体标记的主键字段类型一致
- `ids`：要更新的数据主键id值集合
- `updates`：要更新的数据；key为DbModel的属性名称，Value为具体值

**返回**：更新的数据条数

#### `Delete`

```csharp
async Task<long> IDbProvider.Delete<DbModel, IdType>(params IList<IdType> ids)
```

基于主键id值删除数据，此接口仅支持单主键

**说明 / 注意事项**

不支持指定数据分片路由；若需要，请使用`AsDeletable`方法

- 类型参数 `DbModel`：数据库实体；需被`DbTableAttribute`特性标记
- 类型参数 `IdType`：主键的数据类型，确保和数据实体标记的主键字段类型一致
- `ids`：要删除的数据主键id值集合

**返回**：删除的数据条数

#### `AsQueryable`

```csharp
IDbQueryable<DbModel> IDbProvider.AsQueryable<DbModel>(string? routing) where DbModel : class
```

构建数据库查询接口；用于完成符合条件数据的查询、排序、分页等操作

- 类型参数 `DbModel`：数据库实体；需被`DbTableAttribute`特性标记
- `routing`：路由Key；实现查询分片数据逻辑，具体看数据库是否支持；数据表是否配置分片

**返回**：接口实例

#### `AsUpdatable`

```csharp
IDbUpdatable<DbModel> IDbProvider.AsUpdatable<DbModel>(string? routing) where DbModel : class
```

构建数据库更新接口；用于完成符合条件数据的更新操作

- 类型参数 `DbModel`：数据库实体；需被`DbTableAttribute`特性标记
- `routing`：路由Key；实现更新分片数据逻辑，具体看数据库是否支持；数据表是否配置分片

**返回**：接口实例

#### `AsDeletable`

```csharp
IDbDeletable<DbModel> IDbProvider.AsDeletable<DbModel>(string? routing) where DbModel : class
```

构建数据库删除接口；用于完成符合条件数据的删除操作

- 类型参数 `DbModel`：数据库实体；需被`DbTableAttribute`特性标记
- `routing`：路由Key；实现删除分片数据逻辑，具体看数据库是否支持；数据表是否配置分片

**返回**：接口实例

#### `GetServer`

```csharp
protected DbServerDescriptor GetServer(bool isReadonly)
```

获取数据库服务器地址

- `isReadonly`：是否为只读

#### `CreateBsonCollection`

```csharp
protected IMongoCollection<BsonDocument> CreateBsonCollection<DbModel>(bool isReadonly = true) where DbModel : class
```

构建实体的BsonDocument连接对象

- 类型参数 `DbModel`：数据库实体；需被`DbTableAttribute`特性标记
- `isReadonly`：是否是获取只读数据库服务器配置；默认读操作

#### `CreateCollection`

```csharp
protected IMongoCollection<DbModel> CreateCollection<DbModel>(bool isReadonly = true) where DbModel : class
```

创建数据实体的链接对象

- 类型参数 `DbModel`：数据库实体；需被`DbTableAttribute`特性标记
- `isReadonly`：是否是获取只读数据库服务器配置；默认读操作

---
