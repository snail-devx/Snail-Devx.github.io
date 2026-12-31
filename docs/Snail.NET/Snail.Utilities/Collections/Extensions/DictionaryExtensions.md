---
layout: default
title: DictionaryExtensions
parent: "Collections / Extensions"
ancestor: Snail.Utilities
nav_order: 1
---

> 源码 `src/Snail.Utilities/Collections/Extensions/DictionaryExtensions.cs` · 1 个公开类型 / 6 个公开成员 · [返回包目录](../../README.html)

---

## 类 `DictionaryExtensions`

> 命名空间 `Snail.Utilities.Collections.Extensions` · 定义于第 6 行

```csharp
public static class DictionaryExtensions
```

字典对象扩展

### 方法

#### `Any`

```csharp
public bool Any() => dictionary.Count != 0
```

字典是否有值

1、不是null、不是空字典

2、直接使用自身类型属性判断；不用.Any

#### `ForEach`

```csharp
public void ForEach(in Action<TKey, TValue> each)
```

遍历字典

- `each`：遍历Action

#### `GetOrAdd`

```csharp
public TValue GetOrAdd(in TKey key, in Func<TKey, TValue> addFunc)
```

从字典中获取值；取不到则添加

1、线程安全；唯一性；使用 字典实例 做lock

2、确保addFunc只会被调用一次；解决ConcurrentDictionary中委托调用多次的问题

3、确保写入的同步，不会对字典数据进行遍历读取，否则会报错

- `key`：取值key
- `addFunc`：key不存在时，用于取值添加的委托

**返回**：key对象的value值

#### `Set`

```csharp
public IDictionary<TKey, TValue> Set(in TKey key, in TValue value)
```

为字典设置Key-Value值；不存在添加，存在覆盖

- `key`：key值
- `value`：value值

**返回**：字典本身；方便实现链式调用

#### `TrySet`

```csharp
public IDictionary<TKey, TValue> TrySet(in bool condition, in TKey key, in TValue value)
```

尝试为字典设置Key-Value值；不存在添加，存在覆盖

- `condition`：为true时设置字典值
- `key`：key值
- `value`：value值

**返回**：字典本身；方便实现链式调用

#### `Combine`

```csharp
public IDictionary<TKey, TValue> Combine(params IList<IDictionary<TKey, TValue>>? dicts)
```

字典合并

1、将指定的多个字典对象合并给当前字典

2、key存在则覆盖，不存在添

- `dicts`：要合并给当前字典的对象数据

**返回**：字典本身；方便实现链式调用

---
