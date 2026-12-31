---
layout: default
title: DbProviderCacheProxy
parent: "Database / Components"
ancestor: Snail
nav_order: 7
---

> 源码 `src/Snail/Database/Components/DbProviderCacheProxy.cs` · 1 个公开类型 / 14 个公开成员 · [返回包目录](../../README.html)

---

## 类 `DbProviderCacheProxy`

> 命名空间 `Snail.Database.Components` · 定义于第 15 行

```csharp
public class DbProviderCacheProxy : IDbProviderProxy
```

数据库提供程序的缓存代理

1、对save、insert、update方法操作数据进行缓存

2、分析Save等传入的DbModel类型标注的`DbCacheAttribute`特性，从而确定如何缓存数据

**说明 / 注意事项**

不作为依赖注入组件自动注册，外部根据需要进行选举构建

### 构造方法

| 名称 | 签名 | 说明 |
| --- | --- | --- |
| `DbProviderCacheProxy` | `public DbProviderCacheProxy(IApplication app, IDbProvider provider, ICacher cacher)` | 构造方法 |

### 属性

| 名称 | 签名 | 说明 |
| --- | --- | --- |
| `Provider` | `protected IDbProvider Provider { get; }` | 被代理的数据库提供程序 |

### 字段

| 名称 | 签名 | 说明 |
| --- | --- | --- |
| `App` | `protected readonly IApplication App` | 应用程序 |
| `Cacher` | `protected readonly ICacher Cacher` | 缓存访问器 |

### 方法

#### `Insert`

```csharp
async Task<bool> IDbProvider.Insert<DbModel>(params IList<DbModel> models)
```

插入数据

- 类型参数 `DbModel`：数据库实体；需被`DbTableAttribute`特性标记
- `models`：数据对象集合；可变参数，至少传入一个

#### `Save`

```csharp
async Task<bool> IDbProvider.Save<DbModel>(params IList<DbModel> models)
```

保存数据：存在覆盖，不存在插入

注意事项：部分数据库实现时是先删除后插入；如Mongo数据库、Sql系列数据库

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

#### `NeedCache`

```csharp
protected static bool NeedCache<DbModel>([NotNullWhen(true)] out DbModelProxy? proxy) where DbModel : class
```

是否需要缓存

- 类型参数 `DbModel`
- `proxy`

#### `GetAnalyzer`

```csharp
protected IDbCacheAnalyzer GetAnalyzer(DbCacheAttribute attr)
```

获取缓存分析器

1、指定了解析器，DI注入失败则则报错

- `attr`

#### `SaveCache`

```csharp
protected virtual async Task SaveCache<DbModel>(DbModelProxy proxy, IList<DbModel> models) where DbModel : class
```

保存缓存

**说明 / 注意事项**

1、执行此方法时，`CacheOptions`已强制验证非null

- 类型参数 `DbModel`
- `proxy`
- `models`

#### `LoadCache`

```csharp
protected virtual async Task<IList<DbModel>> LoadCache<DbModel, IdType>(DbModelProxy proxy, IList<IdType> ids) where DbModel : class where IdType : notnull
```

加载缓存

**说明 / 注意事项**

1、执行此方法时，`CacheOptions`已强制验证非null

- 类型参数 `DbModel`
- 类型参数 `IdType`
- `proxy`
- `ids`

#### `DeleteCache`

```csharp
protected virtual async Task DeleteCache<DbModel, IdType>(DbModelProxy proxy, IList<IdType> ids) where DbModel : class where IdType : notnull
```

删除缓存

**说明 / 注意事项**

执行此方法时，`CacheOptions`已强制验证非null

- 类型参数 `DbModel`
- 类型参数 `IdType`
- `proxy`
- `ids`

---
