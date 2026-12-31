---
layout: default
title: ArrayExtensions
parent: "Common / Extensions"
ancestor: Snail.Utilities
nav_order: 1
---

> 源码 `src/Snail.Utilities/Common/Extensions/ArrayExtensions.cs` · 1 个公开类型 / 9 个公开成员 · [返回包目录](../../README.html)

---

## 类 `ArrayExtensions`

> 命名空间 `Snail.Utilities.Common.Extensions` · 定义于第 5 行

```csharp
public static class ArrayExtensions
```

`Array` 扩展；IEnumerable相关；避免进行IEnumerable转换

### 方法

#### `First`

```csharp
public T First() => array.Length > 0 ? array[0] : throw new InvalidOperationException("array is empty")
```

获取数组第一个元素；无则报错

#### `FirstOrDefault`

```csharp
public T? FirstOrDefault() => array.Length > 0 ? array[0] : default
```

获取数组第一个元素，不存在则返回默认值

#### `Last`

```csharp
public T Last() => array.Length > 0 ? array[^1] : throw new InvalidOperationException("array is empty")
```

获取数组的最后一个元素；无责报错

#### `LastOrDefault`

```csharp
public T? LastOrDefault() => array.Length > 0 ? array[^1] : default
```

获取数组的最后一个元素，不存在则返回默认值

#### `IndexOf`

```csharp
public int IndexOf(in T obj) => Array.IndexOf(array, obj)
```

从前往后 搜索元素在数组中的第一个位置索引

- `obj`

**返回**：找到则为第一个匹配项的索引；否则-1。

#### `LastIndexOf`

```csharp
public int LastIndexOf(in T obj) => Array.LastIndexOf(array, obj)
```

从后往前 搜索元素在数组中的最后一个位置索引

- `obj`

**返回**：找到则为最后一个匹配项的索引；否则-1。

#### `Any`

```csharp
public bool Any() => array.Length != 0
```

数组是否有值

1、不是null、不是空数组

2、直接使用自身类型属性判断；不用.Any

#### `Any`

```csharp
public bool Any(in Predicate<T> predicate)
```

数据是否存在符合条件数据

- `predicate`

#### `ForEach`

```csharp
public void ForEach(in Action<T> each)
```

遍历数据

1、不能终止循环遍历

- `each`

---
