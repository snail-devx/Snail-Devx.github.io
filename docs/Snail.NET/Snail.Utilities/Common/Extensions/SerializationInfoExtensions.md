---
layout: default
title: SerializationInfoExtensions
parent: "Common / Extensions"
ancestor: Snail.Utilities
nav_order: 9
---

> 源码 `src/Snail.Utilities/Common/Extensions/SerializationInfoExtensions.cs` · 1 个公开类型 / 4 个公开成员 · [返回包目录](../../README.html)

---

## 类 `SerializationInfoExtensions`

> 命名空间 `Snail.Utilities.Common.Extensions` · 定义于第 7 行

```csharp
public static class SerializationInfoExtensions
```

序列化信息助手类

### 方法

#### `TryAddValue`

```csharp
public static SerializationInfo TryAddValue(this SerializationInfo info, string key, object? value)
```

添加有效数据进行JSON序列化

1、==null 不加入json序列化

2、空字符串不加入JSON序列化

- `info`：JSON序列化信息对象；存储对对象进行序列化或反序列化所需的全部数据
- `key`：JSON的Key值
- `value`：要进行序列化的数据

**返回**：JSON序列化信息对象；方便链式调用

#### `TryAddValue`

```csharp
public static SerializationInfo TryAddValue(this SerializationInfo info, string key, string? value)
```

添加有效`string`进行JSON序列化

1、null、空字符串不进行JSON序列化

- `info`：JSON序列化信息对象；存储对对象进行序列化或反序列化所需的全部数据
- `key`：JSON的Key值
- `value`：要进行序列化的数据

**返回**：JSON序列化信息对象；方便链式调用

#### `TryAddValue`

```csharp
public static SerializationInfo TryAddValue<T>(this SerializationInfo info, string key, IList<T>? value)
```

添加有效数据`IList{T}`进行JSON序列化

1、==null、空集合 不加入JSON序列化

- `info`：JSON序列化信息对象；存储对对象进行序列化或反序列化所需的全部数据
- `key`：JSON的Key值
- `value`：要进行序列化的数据

**返回**：JSON序列化信息对象；方便链式调用

#### `TryAddValue`

```csharp
public static SerializationInfo TryAddValue<T>(this SerializationInfo info, string key, T[]? value)
```

添加有效数据`T`[]进行JSON序列化

1、==null、空数组 不加入JSON序列化

- `info`：JSON序列化信息对象；存储对对象进行序列化或反序列化所需的全部数据
- `key`：JSON的Key值
- `value`：要进行序列化的数据

**返回**：JSON序列化信息对象；方便链式调用

---
