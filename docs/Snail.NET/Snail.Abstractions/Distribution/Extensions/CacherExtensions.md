---
layout: default
title: CacherExtensions
parent: "Distribution / Extensions"
ancestor: Snail.Abstractions
nav_order: 1
---

> 源码 `src/Snail.Abstractions/Distribution/Extensions/CacherExtensions.cs` · 1 个公开类型 / 13 个公开成员 · [返回包目录](../../README.html)

---

## 类 `CacherExtensions`

> 命名空间 `Snail.Abstractions.Distribution.Extensions` · 定义于第 10 行

```csharp
public static class CacherExtensions
```

`ICacher`扩展方法

### 方法

#### `AddObject`

```csharp
public Task<bool> AddObject<T>(string key, T data, long? expireSeconds = null)
```

添加对象缓存

- 类型参数 `T`：缓存数据类型
- `key`：对象Key
- `data`：缓存对象
- `expireSeconds`：过期时间（单位秒）；为null则默认2小时，<=0则始终不过期

**返回**：成功返回true；否则返回false

#### `AddObject`

```csharp
public Task<bool> AddObject<T>(T data, long? expireSeconds = null) where T : IIdentifiable
```

添加对象缓存

- 类型参数 `T`：缓存数据类型
- `data`：缓存对象；需实现`IIdentifiable`，从取主键Id值作为缓存Key
- `expireSeconds`：过期时间（单位秒）；为null则默认2小时，<=0则始终不过期

**返回**：成功返回true；否则返回false

#### `AddObject`

```csharp
public Task<bool> AddObject<T>(IList<T> datas, long? expireSeconds = null) where T : IIdentifiable
```

添加对象缓存

- 类型参数 `T`：缓存数据类型
- `datas`：缓存对象；需实现`IIdentifiable`，从取主键Id值作为缓存Key
- `expireSeconds`：过期时间（单位秒）；为null则默认2小时，<=0则始终不过期

**返回**：成功返回true；否则返回false

#### `GetObject`

```csharp
public async Task<T?> GetObject<T>(string key)
```

获取对象缓存

- 类型参数 `T`：缓存数据类型
- `key`：缓存key

**返回**：存在返回数据，否则Default

#### `GetOrAddObject`

```csharp
public async Task<T?> GetOrAddObject<T>(string id, Func<string, Task<T?>> addFunc, long? expireSeconds = null) where T : IIdentifiable
```

获取或者添加对象缓存

1、基于ids取对象缓存，取不到的数据则加载数据，然后同步添加到缓存中

2、最终把缓存数据和新加载数据合并返回

- 类型参数 `T`
- `id`
- `addFunc`
- `expireSeconds`：过期时间（单位秒）；为null则默认2小时，<=0则始终不过期

#### `GetOrAddObject`

```csharp
public async Task<IList<T>?> GetOrAddObject<T>(IList<string> ids, Func<IList<string>, Task<IList<T>?>> addFunc, long? expireSeconds = null) where T : IIdentifiable
```

获取或者添加对象缓存

1、基于ids取对象缓存，取不到的数据则加载数据，然后同步添加到缓存中

2、最终把缓存数据和新加载数据合并返回

- 类型参数 `T`
- `ids`
- `addFunc`
- `expireSeconds`：过期时间（单位秒）；为null则默认2小时，<=0则始终不过期

#### `AddHash`

```csharp
public Task<bool> AddHash<T>(string hashKey, string dataKey, T data, long? expireSeconds = null)
```

添加hash缓存

- 类型参数 `T`：缓存数据类型
- `hashKey`：hash的key值；类似数据库的表名称
- `dataKey`：缓存数据key
- `data`：缓存数据
- `expireSeconds`：整个hash的过期时间（单位秒）；为null则默认2小时，<=0则始终不过期

**返回**：成功返回true；否则返回false

#### `AddHash`

```csharp
public Task<bool> AddHash<T>(string hashKey, T data, long? expireSeconds = null) where T : IIdentifiable
```

添加hash缓存

- 类型参数 `T`：缓存数据类型
- `hashKey`：hash的key值；类似数据库的表名称
- `data`：缓存对象；需实现`IIdentifiable`，从取主键Id值作为缓存Key
- `expireSeconds`：整个hash的过期时间（单位秒）；为null则默认2小时，<=0则始终不过期

**返回**：成功返回true；否则返回false

#### `AddHash`

```csharp
public Task<bool> AddHash<T>(string hashKey, IList<T> datas, long? expireSeconds = null) where T : IIdentifiable
```

添加hash缓存

- 类型参数 `T`：缓存数据类型
- `hashKey`：hash的key值；类似数据库的表名称
- `datas`：缓存对象；需实现`IIdentifiable`，从取主键Id值作为缓存Key
- `expireSeconds`：整个hash的过期时间（单位秒）；为null则默认2小时，<=0则始终不过期

**返回**：成功返回true；否则返回false

#### `GetHash`

```csharp
public async Task<T?> GetHash<T>(string hashKey, string dataKey)
```

获取hash缓存的指定数据

- 类型参数 `T`：缓存数据类型
- `hashKey`：hash的key值；类似数据库的表名称
- `dataKey`：数据key值

**返回**：缓存值，若不存在则返回Default

#### `GetOrAddHash`

```csharp
public async Task<T?> GetOrAddHash<T>(string hashKey, string id, Func<string, Task<T?>> addFunc, long? expireSeconds = null) where T : IIdentifiable
```

获取或者添加hash缓存

1、基于ids取hash缓存，取不到的数据则加载数据，然后同步添加到缓存中

2、最终把缓存数据和新加载数据合并返回

- 类型参数 `T`
- `hashKey`
- `id`
- `addFunc`
- `expireSeconds`：过期时间（单位秒）；为null则默认2小时，<=0则始终不过期

#### `GetOrAddHash`

```csharp
public async Task<IList<T>?> GetOrAddHash<T>(string hashKey, IList<string> ids, Func<IList<string>, Task<IList<T>>> addFunc, long? expireSeconds = null) where T : IIdentifiable
```

获取或者添加hash缓存

1、基于ids取hash缓存，取不到的数据则加载数据，然后同步添加到缓存中

2、最终把缓存数据和新加载数据合并返回

- 类型参数 `T`
- `hashKey`
- `ids`
- `addFunc`
- `expireSeconds`：过期时间（单位秒）；为null则默认2小时，<=0则始终不过期

#### `AddSortedSet`

```csharp
public Task<bool> AddSortedSet<T>(string key, T data, double score, long? expireSeconds = null) where T : notnull
```

添加SortedSet缓存

- 类型参数 `T`：缓存数据类型
- `key`：缓存key
- `data`：缓存数据
- `score`：数据分数，用于排序使用
- `expireSeconds`：整个SortedSet的过期时间（单位秒）；为null则默认2小时，<=0则始终不过期

**返回**：成功返回true，否则返回false

---
