---
layout: default
title: LockList
parent: Collections
ancestor: Snail.Utilities
nav_order: 3
---

> 源码 `src/Snail.Utilities/Collections/LockList.cs` · 1 个公开类型 / 20 个公开成员 · [返回包目录](../README.html)

---

## 类 `LockList`

> 命名空间 `Snail.Utilities.Collections` · 定义于第 17 行

```csharp
public sealed class LockList<T> : Disposable, IDisposable where T : notnull
```

加锁列表

1、线程安全，支持多线程读写

2、提供简单的读取和写入、遍历逻辑。仅满足自身业务需求，不建议对外大量使用

**说明 / 注意事项**

注意事项：

1、 内部使用`List{T}`完成数据存储

- 类型参数 `T`：列表数据类型，仅支持引用数据类型

### 构造方法

| 名称 | 签名 | 说明 |
| --- | --- | --- |
| `LockList` | `public LockList() { }` | 构造方法 |

### 属性

| 名称 | 签名 | 说明 |
| --- | --- | --- |
| `Count` | `public int Count => _items.Count` | 列表长度 |

### 方法

#### `Add`

```csharp
public LockList<T> Add(in T obj)
```

添加数据

- `obj`：要添加的数据；为null报错
- 异常 `ArgumentNullException`

**返回**：返回自身；方便链式调用

#### `AddRange`

```csharp
public LockList<T> AddRange(in LockList<T> objs)
```

批量添加数据

- `objs`

#### `AddRange`

```csharp
public LockList<T> AddRange(in IList<T> objs)
```

批量添加数据

- `objs`：要添加的数据列表；存在为null的数据报错
- 异常 `ArgumentException`

**返回**：返回自身；方便链式调用

#### `AddRange`

```csharp
public LockList<T> AddRange(in IEnumerable<T> objs)
```

批量添加数据

- `objs`：要添加的数据列表
- 异常 `ArgumentException`

**返回**：返回自身；方便链式调用

#### `Replace`

```csharp
public LockList<T> Replace(in Predicate<T> predict, in T obj)
```

把符合条件数据干掉，并把新数据加进去

**说明 / 注意事项**

完全是想节省一次写锁加入，否则先removeall，再add即可

- `predict`：断言，替换哪些数据
- `obj`：要替换的数据，为null报错
- 异常 `ArgumentNullException`

**返回**：返回自身；方便链式调用

#### `Any`

```csharp
public bool Any(in Func<T, bool> predicate)
```

判断是否存在符合条件的数据

- `predicate`

#### `Get`

```csharp
public T? Get(in Func<T, bool> predicate, in bool isDescending)
```

获取数据；等价于FirstOrDefault

- `predicate`：查找数据的断言
- `isDescending`：从前往后查，还是从后往前查。默认从前往后

#### `GetAll`

```csharp
public IList<T> GetAll(in Func<T, bool> predicate)
```

获取符合条件的所有数据

- `predicate`：查找数据的断言

#### `GetOrAdd`

```csharp
public T? GetOrAdd(in Predicate<T> predicate, in Func<T?> addFunc)
```

获取数据，不存在时添加

- `predicate`：查找数据的断言
- `addFunc`：构建实例数据委托；数据查找失败时，调用此委托构建新数据加入

#### `GetOrAdd`

```csharp
public T? GetOrAdd(in Predicate<T> predicate, in bool isDescending, in Func<T?> addFunc)
```

获取数据，不存在时添加

- `predicate`：查找数据的断言
- `isDescending`：从前往后查，还是从后往前查。默认从前往后
- `addFunc`：构建实例数据委托；数据查找失败时，调用此委托构建新数据加入

#### `Foreach`

```csharp
public void Foreach(in Action<T> action)
```

遍历数据

- `action`

#### `AsEnumerable`

```csharp
public IEnumerable<T> AsEnumerable()
```

可枚举对象

#### `ToList`

```csharp
public IList<T> ToList()
```

将实例组装成通用List集合

#### `Remove`

```csharp
public LockList<T> Remove(in Func<T, bool> predict, in bool isDescending = false)
```

移除符合条件的数据第一个数据

- `predict`：查找数据的断言
- `isDescending`：从前往后查，还是从后往前查。默认从前往后

#### `Remove`

```csharp
public void Remove(in T obj)
```

移除指定数据

- `obj`

#### `RemoveAll`

```csharp
public void RemoveAll(in Predicate<T> predicate)
```

移除符合条件的所有数据

- `predicate`：查找数据的断言

#### `Clear`

```csharp
public void Clear()
```

清空字典

#### `Dispose`

```csharp
protected override void Dispose(bool disposing)
```

对象释放

- `disposing`

---
