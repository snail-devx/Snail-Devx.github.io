---
layout: default
title: LockMap
parent: Collections
ancestor: Snail.Utilities
nav_order: 4
---

> 源码 `src/Snail.Utilities/Collections/LockMap.cs` · 1 个公开类型 / 14 个公开成员 · [返回包目录](../README.html)

---

## 类 `LockMap`

> 命名空间 `Snail.Utilities.Collections` · 定义于第 16 行

```csharp
public sealed class LockMap<TKey, TValue> : Disposable, IDisposable where TKey : notnull
```

加锁键值字典类

1、线程安全，优化ConcurrentDictionary.GetOrAdd委托多次调用的问题

2、提供简单的读取和写入、遍历逻辑。仅满足自身业务需求，不建议对外大量使用

**说明 / 注意事项**

注意事项

1、使用`Dictionary{TKey, TValue}`做数据存储，Key无序；后续考虑优化数据结构，实现Key有序

### 构造方法

| 名称 | 签名 | 说明 |
| --- | --- | --- |
| `LockMap` | `public LockMap() : this(dict: null)` | 构造方法 |

### 属性

| 名称 | 签名 | 说明 |
| --- | --- | --- |
| `Count` | `public int Count => _dict.Count` | 字典长度 |

### 方法

#### `GetOrAdd`

```csharp
public TValue GetOrAdd(in TKey key, in Func<TKey, TValue> addFunc)
```

获取指定Key的数据，不存在时执行添加

- `key`
- `addFunc`：对应Key不存在时，调用此委托构建新值存入字典中

#### `GetOrAdd`

```csharp
public TValue GetOrAdd<Param>(in TKey key, in Func<Param, TValue> addFunc, Param param1)
```

获取指定Key的数据，不存在则执行添加

- 类型参数 `Param`
- `key`
- `addFunc`：添加值的委托
- `param1`：传递给`addFunc`的参数

#### `Set`

```csharp
public void Set(in TKey key, in TValue value)
```

设置key、value值；存在替换，不存在添加

- `key`
- `value`

#### `Remove`

```csharp
public void Remove(in TKey key)
```

移除指定Key数据

- `key`

#### `Remove`

```csharp
public bool Remove(in TKey key, out TValue? value)
```

移除指定Key数据

- `key`
- `value`：移除的数据值

**返回**：移除成功返回true；否则false

#### `Clear`

```csharp
public void Clear()
```

清空字典

#### `TryGetValue`

```csharp
public bool TryGetValue(in TKey key, out TValue? value)
```

尝试获取指定key数据

- `key`
- `value`

#### `HasKey`

```csharp
public bool HasKey(in TKey key)
```

字典中是否存在指定Key

- `key`

#### `HasValue`

```csharp
public bool HasValue(in TValue value)
```

字典中是否存在指定Value

- `value`

#### `Any`

```csharp
public bool Any()
```

是否有数据

#### `ForEach`

```csharp
public void ForEach(in Action<TKey, TValue> each)
```

遍历字典：无序，不可中断遍历

- `each`

#### `Dispose`

```csharp
protected override void Dispose(bool disposing)
```

对象释放

- `disposing`

---
