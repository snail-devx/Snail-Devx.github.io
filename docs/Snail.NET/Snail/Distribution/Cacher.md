---
layout: default
title: Cacher
parent: Distribution
ancestor: Snail
nav_order: 2
---

> 源码 `src/Snail/Distribution/Cacher.cs` · 1 个公开类型 / 26 个公开成员 · [返回包目录](../README.html)

---

## 类 `Cacher`

> 命名空间 `Snail.Distribution` · 定义于第 11 行

```csharp
public sealed class Cacher : ICacher
```

分布式缓存器

### 构造方法

| 名称 | 签名 | 说明 |
| --- | --- | --- |
| `Cacher` | `public Cacher(IServerOptions server, ICacheProvider provider)` | 构造方法 |

**`Cacher` 补充说明**

- `server`：缓存服务器配置选项
- `provider`：缓存提供程序，用于实际读写缓存

### 方法

#### `AddObject`

```csharp
Task<bool> ICacher.AddObject<T>(IDictionary<string, T> datas, long? expireSeconds)
```

添加对象缓存

- 类型参数 `T`：缓存数据类型
- `datas`：缓存数据字典，Key为缓存key，Value为缓存数据
- `expireSeconds`：过期时间（单位秒）；为null则默认2小时，<=0则始终不过期

**返回**：成功返回true；否则返回false

#### `HasObject`

```csharp
Task<bool> ICacher.HasObject<T>(string key)
```

判断对象缓存是否存在

- 类型参数 `T`：缓存数据类型
- `key`：缓存key

**返回**：存在返回true，否则返回false

#### `GetObject`

```csharp
Task<IList<T>> ICacher.GetObject<T>(IList<string> keys)
```

获取对象缓存

- 类型参数 `T`：缓存数据类型
- `keys`：缓存key数组

**返回**：缓存数据集合

#### `RemoveObject`

```csharp
Task<bool> ICacher.RemoveObject<T>(IList<string> keys)
```

移除对象缓存

- 类型参数 `T`：缓存数据类型
- `keys`：缓存key数组

**返回**：成功返回true；否则返回false

#### `AddHash`

```csharp
Task<bool> ICacher.AddHash<T>(string hashKey, IDictionary<string, T> datas, long? expireSeconds)
```

添加hash缓存

- 类型参数 `T`：缓存数据类型
- `hashKey`：hash的key值；类似数据库的表名称
- `datas`：缓存数据字典，Key为缓存key，Value为缓存数据
- `expireSeconds`：整个hash的过期时间（单位秒）；为null则默认2小时，<=0则始终不过期

**返回**：成功返回true；否则返回false

#### `HasHash`

```csharp
Task<bool> ICacher.HasHash<T>(string hashKey)
```

判断hash缓存是否存在

- 类型参数 `T`：缓存数据类型
- `hashKey`：hash的key值；类似数据库的表名称

**返回**：存在返回true，否则返回false

#### `HasHash`

```csharp
Task<bool> ICacher.HasHash<T>(string hashKey, string dataKey)
```

判断hash缓存的指定数据是否存在

- 类型参数 `T`：缓存数据类型
- `hashKey`：hash的key值；类似数据库的表名称
- `dataKey`：缓存数据key值

**返回**：存在返回true，否则返回false

#### `GetHashLen`

```csharp
Task<long> ICacher.GetHashLen<T>(string hashKey)
```

获取hash缓存的数据量

- 类型参数 `T`：缓存数据类型
- `hashKey`：hash的key值；类似数据库的表名称

**返回**：缓存数据个数

#### `GetHashKeys`

```csharp
Task<IList<string>> ICacher.GetHashKeys<T>(string hashKey)
```

获取hash缓存的所有数据key值

- 类型参数 `T`：缓存数据类型
- `hashKey`：hash的key值；类似数据库的表名称

**返回**：数据key列表

#### `GetHash`

```csharp
Task<IDictionary<string, T>> ICacher.GetHash<T>(string hashKey)
```

获取hash缓存的所有数据

- 类型参数 `T`：缓存数据类型
- `hashKey`：hash的key值；类似数据库的表名称

**返回**：缓存数据字典，Key为缓存key，Value为缓存数据

#### `GetHash`

```csharp
Task<IList<T>> ICacher.GetHash<T>(string hashKey, IList<string> dataKeys)
```

获取hash缓存的指定数据

- 类型参数 `T`：缓存数据类型
- `hashKey`：hash的key值；类似数据库的表名称
- `dataKeys`：缓存数据key数组

**返回**：缓存数据集合

#### `RemoveHash`

```csharp
Task<bool> ICacher.RemoveHash<T>(string hashKey)
```

移除hash缓存

- 类型参数 `T`：缓存数据类型
- `hashKey`：hash的key值；类似数据库的表名称

**返回**：成功返回true；否则返回false

#### `RemoveHash`

```csharp
Task<bool> ICacher.RemoveHash<T>(string hashKey, IList<string> dataKeys)
```

移除hash缓存的指定数据

- 类型参数 `T`：缓存数据类型
- `hashKey`：hash的key值；类似数据库的表名称
- `dataKeys`：缓存数据key数组

**返回**：成功返回true，否则返回false

#### `AddSortedSet`

```csharp
Task<bool> ICacher.AddSortedSet<T>(string key, IDictionary<T, double> datas, long? expireSeconds)
```

添加SortedSet缓存

- 类型参数 `T`：缓存数据类型
- `key`：缓存key
- `datas`：缓存数据字典，Key数据对象，Value为分数
- `expireSeconds`：整个SortedSet的过期时间（单位秒）；为null则默认2小时，<=0则始终不过期

**返回**：成功返回true，否则返回false

#### `HasSortedSet`

```csharp
Task<bool> ICacher.HasSortedSet<T>(string key)
```

判断SortedSet缓存是否存在

- 类型参数 `T`：缓存数据类型
- `key`：缓存key

**返回**：存在返回true，否则返回false

#### `GetSortedSetLen`

```csharp
Task<long> ICacher.GetSortedSetLen<T>(string key)
```

获取SortedSet缓存的数据量

- 类型参数 `T`：缓存数据类型
- `key`：缓存key

**返回**：缓存数据个数

#### `GetSortedSetRank`

```csharp
Task<long?> ICacher.GetSortedSetRank<T>(string key, T data, bool ascending)
```

获取SortedSet缓存的指定数据索引值

- 类型参数 `T`：缓存数据类型
- `key`：缓存key
- `data`：数据对象
- `ascending`：升序还是降序，true升序，false降序

**返回**：数据存在则返回具体索引位置；否则返回null

#### `GetSortedSet`

```csharp
Task<IList<T>> ICacher.GetSortedSet<T>(string key, long startRank, long endRank, bool ascending)
```

获取SortedSet缓存下指定索引范围数据

- 类型参数 `T`：缓存数据类型
- `key`：缓存key
- `startRank`：起始位置
- `endRank`：结束位置；传-1表示到整个set结尾
- `ascending`：升序还是降序，true升序，false降序

**返回**：缓存数据列表

#### `GetSortedSetWithScore`

```csharp
Task<IDictionary<T, double>> ICacher.GetSortedSetWithScore<T>(string key, long startRank, long endRank, bool ascending)
```

获取SortedSet缓存下指定索引范围数据，包含分数值

- 类型参数 `T`：缓存数据类型
- `key`：缓存key
- `startRank`：起始位置
- `endRank`：结束位置；传-1表示到整个set结尾
- `ascending`：升序还是降序，true升序，false降序

**返回**：缓存数据字典，key为缓存数据，value为分数值

#### `GetSortedSet`

```csharp
Task<IList<T>> ICacher.GetSortedSet<T>(string key, double startScore, double endScore, bool ascending)
```

获取SortedSet缓存下指定分数范围数据

- 类型参数 `T`：缓存数据类型
- `key`：缓存key
- `startScore`：起始排序分数值
- `endScore`：结束排序分数值
- `ascending`：升序还是降序，true升序，false降序

**返回**：缓存数据列表

#### `GetSortedSetWithScore`

```csharp
Task<IDictionary<T, double>> ICacher.GetSortedSetWithScore<T>(string key, double startScore, double endScore, bool ascending)
```

获取SortedSet缓存下指定分数范围数据，包含分数值

- 类型参数 `T`：缓存数据类型
- `key`：缓存key
- `startScore`：起始排序分数值
- `endScore`：结束排序分数值
- `ascending`：升序还是降序，true升序，false降序

**返回**：缓存数据字典，key为缓存数据，value为分数值

#### `RemoveSortedSet`

```csharp
Task<bool> ICacher.RemoveSortedSet<T>(string key)
```

移除SortedSet缓存

- 类型参数 `T`：缓存数据类型
- `key`：缓存key

**返回**：成功返回true；否则返回false

#### `RemoveSortedSet`

```csharp
Task<bool> ICacher.RemoveSortedSet<T>(string key, IList<T> datas)
```

移除SortedSet缓存下指定数据

- 类型参数 `T`：缓存数据类型
- `key`：缓存key
- `datas`：缓存数据集合

**返回**：成功返回true；否则返回false

#### `RemoveSortedSet`

```csharp
Task<bool> ICacher.RemoveSortedSet<T>(string key, long startRank, long endRank)
```

移除SortedSet缓存下指定索引范围数据

- 类型参数 `T`：缓存数据类型
- `key`：缓存key
- `startRank`：起始位置
- `endRank`：结束位置；传-1表示到整个set结尾

**返回**：成功返回true；否则返回false

#### `RemoveSortedSet`

```csharp
Task<bool> ICacher.RemoveSortedSet<T>(string key, double startScore, double endScore)
```

移除SortedSet缓存下指定分数范围数据

- 类型参数 `T`：缓存数据类型
- `key`：缓存key
- `startScore`：起始排序分数值
- `endScore`：结束排序分数值

**返回**：成功返回true；否则返回false

---
