---
layout: default
title: RedisCacheProvider
parent: Snail.Redis
ancestor: Snail.Redis
nav_order: 1
---

> 源码 `src/Snail.Redis/RedisCacheProvider.cs` · 1 个公开类型 / 26 个公开成员 · [返回包目录](README.html)

---

## 类 `RedisCacheProvider`

> 命名空间 `Snail.Redis` · 定义于第 15 行

```csharp
public class RedisCacheProvider : ICacheProvider
```

Redis实现的缓存提供程序

### 构造方法

| 名称 | 签名 | 说明 |
| --- | --- | --- |
| `RedisCacheProvider` | `public RedisCacheProvider(RedisManager manager)` | 构造方法 |

**`RedisCacheProvider` 补充说明**

- `manager`

### 方法

#### `AddObject`

```csharp
async Task<bool> ICacheProvider.AddObject<T>(IDictionary<string, T> datas, long? expireSeconds, IServerOptions server)
```

添加对象缓存

- 类型参数 `T`：缓存数据类型
- `datas`：缓存数据字典，Key为缓存key，Value为缓存数据
- `expireSeconds`：过期时间（单位秒）；为null则默认2小时，<=0则始终不过期
- `server`：缓存服务器配置选项

**返回**：成功返回true；否则返回false

#### `HasObject`

```csharp
Task<bool> ICacheProvider.HasObject<T>(string key, IServerOptions server)
```

判断对象缓存是否存在

- 类型参数 `T`：缓存数据类型
- `key`：缓存key
- `server`：缓存服务器配置选项

**返回**：存在返回true，否则返回false

#### `GetObject`

```csharp
async Task<IList<T>> ICacheProvider.GetObject<T>(IList<string> keys, IServerOptions server)
```

获取对象缓存

- 类型参数 `T`：缓存数据类型
- `keys`：缓存key数组
- `server`：缓存服务器配置选项

**返回**：缓存数据集合

#### `RemoveObject`

```csharp
Task<bool> ICacheProvider.RemoveObject<T>(IList<string> keys, IServerOptions server)
```

移除对象缓存

- 类型参数 `T`：缓存数据类型
- `keys`：缓存key数组
- `server`：缓存服务器配置选项

**返回**：成功返回true；否则返回false

#### `AddHash`

```csharp
async Task<bool> ICacheProvider.AddHash<T>(string hashKey, IDictionary<string, T> datas, long? expireSeconds, IServerOptions server)
```

添加hash缓存

- 类型参数 `T`：缓存数据类型
- `hashKey`：hash的key值；类似数据库的表名称
- `datas`：缓存数据字典，Key为缓存key，Value为缓存数据
- `expireSeconds`：整个hash的过期时间（单位秒）；为null则默认2小时，<=0则始终不过期
- `server`：缓存服务器配置选项

**返回**：成功返回true；否则返回false

#### `HasHash`

```csharp
Task<bool> ICacheProvider.HasHash<T>(string hashKey, IServerOptions server)
```

判断hash缓存是否存在

- 类型参数 `T`：缓存数据类型
- `hashKey`：hash的key值；类似数据库的表名称
- `server`：缓存服务器配置选项

**返回**：存在返回true，否则返回false

#### `HasHash`

```csharp
Task<bool> ICacheProvider.HasHash<T>(string hashKey, string dataKey, IServerOptions server)
```

判断hash缓存的指定数据是否存在

- 类型参数 `T`：缓存数据类型
- `hashKey`：hash的key值；类似数据库的表名称
- `dataKey`：缓存数据key值
- `server`：缓存服务器配置选项

**返回**：存在返回true，否则返回false

#### `GetHashLen`

```csharp
Task<long> ICacheProvider.GetHashLen<T>(string hashKey, IServerOptions server)
```

获取hash缓存的数据量

- 类型参数 `T`：缓存数据类型
- `hashKey`：hash的key值；类似数据库的表名称
- `server`：缓存服务器配置选项

**返回**：缓存数据个数

#### `GetHashKeys`

```csharp
async Task<IList<string>> ICacheProvider.GetHashKeys<T>(string hashKey, IServerOptions server)
```

获取hash缓存的所有数据key值

- 类型参数 `T`：缓存数据类型
- `hashKey`：hash的key值；类似数据库的表名称
- `server`：缓存服务器配置选项

**返回**：数据key列表

#### `GetHash`

```csharp
async Task<IDictionary<string, T>> ICacheProvider.GetHash<T>(string hashKey, IServerOptions server)
```

获取hash缓存的所有数据

- 类型参数 `T`：缓存数据类型
- `hashKey`：hash的key值；类似数据库的表名称
- `server`：缓存服务器配置选项

**返回**：缓存数据字典，Key为缓存key，Value为缓存数据

#### `GetHash`

```csharp
async Task<IList<T>> ICacheProvider.GetHash<T>(string hashKey, IList<string> dataKeys, IServerOptions server)
```

获取hash缓存的指定数据

- 类型参数 `T`：缓存数据类型
- `hashKey`：hash的key值；类似数据库的表名称
- `dataKeys`：缓存数据key数组
- `server`：缓存服务器配置选项

**返回**：缓存数据集合

#### `RemoveHash`

```csharp
Task<bool> ICacheProvider.RemoveHash<T>(string hashKey, IServerOptions server)
```

移除hash缓存

- 类型参数 `T`：缓存数据类型
- `hashKey`：hash的key值；类似数据库的表名称
- `server`：缓存服务器配置选项

**返回**：成功返回true；否则返回false

#### `RemoveHash`

```csharp
async Task<bool> ICacheProvider.RemoveHash<T>(string hashKey, IList<string> dataKeys, IServerOptions server)
```

移除hash缓存的指定数据

- 类型参数 `T`：缓存数据类型
- `hashKey`：hash的key值；类似数据库的表名称
- `dataKeys`：缓存数据key数组
- `server`：缓存服务器配置选项

**返回**：成功返回true，否则返回false

#### `AddSortedSet`

```csharp
async Task<bool> ICacheProvider.AddSortedSet<T>(string key, IDictionary<T, double> datas, long? expireSeconds, IServerOptions server)
```

添加SortedSet缓存

- 类型参数 `T`：缓存数据类型
- `key`：缓存key
- `datas`：缓存数据字典，Key数据对象，Value为分数
- `expireSeconds`：整个SortedSet的过期时间（单位秒）；为null则默认2小时，<=0则始终不过期
- `server`：缓存服务器配置选项

**返回**：成功返回true，否则返回false

#### `HasSortedSet`

```csharp
Task<bool> ICacheProvider.HasSortedSet<T>(string key, IServerOptions server)
```

判断SortedSet缓存是否存在

- 类型参数 `T`：缓存数据类型
- `key`：缓存key
- `server`：缓存服务器配置选项

**返回**：存在返回true，否则返回false

#### `GetSortedSetLen`

```csharp
Task<long> ICacheProvider.GetSortedSetLen<T>(string key, IServerOptions server)
```

获取SortedSet缓存的数据量

- 类型参数 `T`：缓存数据类型
- `key`：缓存key
- `server`：缓存服务器配置选项

**返回**：缓存数据个数

#### `GetSortedSetRank`

```csharp
Task<long?> ICacheProvider.GetSortedSetRank<T>(string key, T data, bool ascending, IServerOptions server)
```

获取SortedSet缓存的指定数据索引值

- 类型参数 `T`：缓存数据类型
- `key`：缓存key
- `data`：数据对象
- `ascending`：升序还是降序，true升序，false降序
- `server`：缓存服务器配置选项

**返回**：数据存在则返回具体索引位置；否则返回null

#### `GetSortedSet`

```csharp
async Task<IList<T>> ICacheProvider.GetSortedSet<T>(string key, long startRank, long endRank, bool ascending, IServerOptions server)
```

获取SortedSet缓存下指定索引范围数据

- 类型参数 `T`：缓存数据类型
- `key`：缓存key
- `startRank`：起始位置
- `endRank`：结束位置；传-1表示到整个set结尾
- `ascending`：升序还是降序，true升序，false降序
- `server`：缓存服务器配置选项

**返回**：缓存数据列表

#### `GetSortedSetWithScore`

```csharp
async Task<IDictionary<T, double>> ICacheProvider.GetSortedSetWithScore<T>(string key, long startRank, long endRank, bool ascending, IServerOptions server)
```

获取SortedSet缓存下指定索引范围数据，包含分数值

- 类型参数 `T`：缓存数据类型
- `key`：缓存key
- `startRank`：起始位置
- `endRank`：结束位置；传-1表示到整个set结尾
- `ascending`：升序还是降序，true升序，false降序
- `server`：缓存服务器配置选项

**返回**：缓存数据字典，key为缓存数据，value为分数值

#### `GetSortedSet`

```csharp
async Task<IList<T>> ICacheProvider.GetSortedSet<T>(string key, double startScore, double endScore, bool ascending, IServerOptions server)
```

获取SortedSet缓存下指定分数范围数据

- 类型参数 `T`：缓存数据类型
- `key`：缓存key
- `startScore`：起始排序分数值
- `endScore`：结束排序分数值
- `ascending`：升序还是降序，true升序，false降序
- `server`：缓存服务器配置选项

**返回**：缓存数据列表

#### `GetSortedSetWithScore`

```csharp
async Task<IDictionary<T, double>> ICacheProvider.GetSortedSetWithScore<T>(string key, double startScore, double endScore, bool ascending, IServerOptions server)
```

获取SortedSet缓存下指定分数范围数据，包含分数值

- 类型参数 `T`：缓存数据类型
- `key`：缓存key
- `startScore`：起始排序分数值
- `endScore`：结束排序分数值
- `ascending`：升序还是降序，true升序，false降序
- `server`：缓存服务器配置选项

**返回**：缓存数据字典，key为缓存数据，value为分数值

#### `RemoveSortedSet`

```csharp
Task<bool> ICacheProvider.RemoveSortedSet<T>(string key, IServerOptions server)
```

移除SortedSet缓存

- 类型参数 `T`：缓存数据类型
- `key`：缓存key
- `server`：缓存服务器配置选项

**返回**：成功返回true；否则返回false

#### `RemoveSortedSet`

```csharp
async Task<bool> ICacheProvider.RemoveSortedSet<T>(string key, IList<T> datas, IServerOptions server)
```

移除SortedSet缓存下指定数据

- 类型参数 `T`：缓存数据类型
- `key`：缓存key
- `datas`：缓存数据集合
- `server`：缓存服务器配置选项

**返回**：成功返回true；否则返回false

#### `RemoveSortedSet`

```csharp
async Task<bool> ICacheProvider.RemoveSortedSet<T>(string key, long startRank, long endRank, IServerOptions server)
```

移除SortedSet缓存下指定索引范围数据

- 类型参数 `T`：缓存数据类型
- `key`：缓存key
- `startRank`：起始位置
- `endRank`：结束位置；传-1表示到整个set结尾
- `server`：缓存服务器配置选项

**返回**：成功返回true；否则返回false

#### `RemoveSortedSet`

```csharp
async Task<bool> ICacheProvider.RemoveSortedSet<T>(string key, double startScore, double endScore, IServerOptions server)
```

移除SortedSet缓存下指定分数范围数据

- 类型参数 `T`：缓存数据类型
- `key`：缓存key
- `startScore`：起始排序分数值
- `endScore`：结束排序分数值
- `server`：缓存服务器配置选项

**返回**：成功返回true；否则返回false

---
