---
layout: default
title: CacheAspectHelper
parent: "Distribution / Utils"
ancestor: Snail.Aspect
nav_order: 1
---

> 源码 `src/Snail.Aspect/Distribution/Utils/CacheAspectHelper.cs` · 1 个公开类型 / 6 个公开成员 · [返回包目录](../../README.html)

---

## 类 `CacheAspectHelper`

> 命名空间 `Snail.Aspect.Distribution.Utils` · 定义于第 9 行

```csharp
public static class CacheAspectHelper
```

Cache面相切面编程助手方法；用于运行时辅助操作缓存数据

### 方法

#### `CombineDataKey`

```csharp
public static string CombineDataKey(string dataKey, string dataKeyPrefix)
```

组合缓存数据Key

- `dataKey`
- `dataKeyPrefix`

#### `CombineDataKey`

```csharp
public static IList<string>? CombineDataKey(IList<string> dataKeys, string dataKeyPrefix)
```

组合缓存数据Key

- `dataKeys`
- `dataKeyPrefix`

#### `CombineDataKey`

```csharp
public static string[]? CombineDataKey(string[] dataKeys, string dataKeyPrefix)
```

组合缓存数据Key

- `dataKeys`
- `dataKeyPrefix`

#### `BuildCacheMap`

```csharp
public static IDictionary<string, T> BuildCacheMap<T>(T data, Func<T, string> keyFunc, string? dataKeyPrefix = null)
```

构建缓存数据

- 类型参数 `T`
- `data`：要缓存的数据对象
- `keyFunc`：获取数据Key的委托
- `dataKeyPrefix`：数据Key的前缀，无则忽略

**返回**：保存缓存时所需的字典数据

#### `BuildCacheMap`

```csharp
public static IDictionary<string, T> BuildCacheMap<T>(IList<T> datas, Func<T, string> keyFunc, string? dataKeyPrefix = null)
```

构建缓存数据

- 类型参数 `T`
- `datas`：要缓存的数据对象
- `keyFunc`：获取数据Key的委托
- `dataKeyPrefix`：数据Key的前缀，无则忽略

**返回**：保存缓存时所需的字典数据

#### `BuildCacheMap`

```csharp
public static IDictionary<string, T> BuildCacheMap<T>(T[] datas, Func<T, string> keyFunc, string? dataKeyPrefix = null)
```

构建缓存数据

- 类型参数 `T`
- `datas`：要缓存的数据对象
- `keyFunc`：获取数据Key的委托
- `dataKeyPrefix`：数据Key的前缀，无则忽略

**返回**：保存缓存时所需的字典数据

---
