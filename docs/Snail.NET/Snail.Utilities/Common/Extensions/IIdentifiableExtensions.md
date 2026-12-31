---
layout: default
title: IIdentifiableExtensions
parent: "Common / Extensions"
ancestor: Snail.Utilities
nav_order: 6
---

> 源码 `src/Snail.Utilities/Common/Extensions/IIdentifiableExtensions.cs` · 1 个公开类型 / 3 个公开成员 · [返回包目录](../../README.html)

---

## 类 `IIdentifiableExtensions`

> 命名空间 `Snail.Utilities.Common.Extensions` · 定义于第 8 行

```csharp
public static class IIdentifiableExtensions
```

`IIdentifiable`扩展方法

### 方法

#### `ToDictionary`

```csharp
public Dictionary<string, T> ToDictionary()
```

转为字典

1、key为`Id`值，value为数据自身

#### `AddTo`

```csharp
public IList<T> AddTo(IDictionary<string, T> map)
```

将`datas`数据添加到字典中

1、`Id`作为字典的Key值

2、若key值为null，则忽略添加；若`map`为null，则忽略

- `map`

#### `AddTo`

```csharp
public T AddTo(IDictionary<string, T> map)
```

将`data`添加到字典中

1、`Id`作为字典的Key值

2、若key值为null，则忽略添加；若`map`为null，则忽略

- `map`

---
