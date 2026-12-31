---
layout: default
title: ListExtensions
parent: "Collections / Extensions"
ancestor: Snail.Utilities
nav_order: 3
---

> 源码 `src/Snail.Utilities/Collections/Extensions/ListExtensions.cs` · 1 个公开类型 / 15 个公开成员 · [返回包目录](../../README.html)

---

## 类 `ListExtensions`

> 命名空间 `Snail.Utilities.Collections.Extensions` · 定义于第 7 行

```csharp
public static class ListExtensions
```

`IList{T}`相关扩展方法；IEnumerable相关；避免进行IEnumerable转换

### 方法

#### `TryAdd`

```csharp
public IList<T> TryAdd(T? value)
```

尝试添加元素，值为null则不添加

- `value`

#### `TryAddRange`

```csharp
public IList<T> TryAddRange(IEnumerable<T>? datas)
```

尝试将`datas`集合数据，追加到`lst`中

- `datas`

#### `TryAddRange`

```csharp
public IList<T> TryAddRange(IList<T>? datas)
```

尝试将`datas`集合数据，追加到`lst`中

- `datas`

#### `TryInsert`

```csharp
public IList<T> TryInsert(T? data)
```

尝试将`data`插入到`lst`中

1、插入到索引0位置

- `data`

#### `TryInsertRange`

```csharp
public IList<T> TryInsertRange(IList<T>? datas)
```

尝试将`datas`插入到`lst`中

1、插入到索引0位置

- `datas`

#### `InsertTo`

```csharp
public IList<T> InsertTo(List<T> target)
```

将`lst`插入到`target`列表集合中

1、插入到索引0位置

- `target`

#### `InsertTo`

```csharp
public IList<T> InsertTo(IList<T> target)
```

将`lst`插入到`target`列表集合中

1、插入到索引0位置

- `target`

#### `First`

```csharp
public T First() => lst.Count > 0 ? lst[0] : throw new InvalidOperationException("lst is empty")
```

获取集合第一个元素；无则报错

#### `FirstOrDefault`

```csharp
public T? FirstOrDefault() => lst.Count > 0 ? lst[0] : default
```

获取集合第一个元素，不存在则返回默认值

#### `Last`

```csharp
public T Last() => lst.Count > 0 ? lst[lst.Count - 1] : throw new InvalidOperationException("lst is empty")
```

获取集合的最后一个元素；无责报错

#### `LastOrDefault`

```csharp
public T? LastOrDefault() => lst.Count > 0 ? lst[lst.Count - 1] : default
```

获取集合的最后一个元素，不存在则返回默认值

#### `IndexOf`

```csharp
public int IndexOf(in Predicate<T> predicate)
```

从前往后 查找元素在列表中的第一个位置索引

- `predicate`：断言委托

**返回**：存在返回索引位置，否则返回-1

#### `LastIndexOf`

```csharp
public int LastIndexOf(in Predicate<T> predicate)
```

从后往前 查找元素在列表中的第一个位置索引

- `predicate`：断言委托

**返回**：存在返回索引位置，否则返回-1

#### `Any`

```csharp
public bool Any() => lst.Count != 0
```

列表是否有值

1、不是null、不是空列表

2、直接使用自身类型属性判断；不用.Any

#### `ForEach`

```csharp
public void ForEach(Action<T> each)
```

遍历列表

1、不能终止循环遍历

- `each`

---
