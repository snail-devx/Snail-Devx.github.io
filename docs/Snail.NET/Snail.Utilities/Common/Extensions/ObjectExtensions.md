---
layout: default
title: ObjectExtensions
parent: "Common / Extensions"
ancestor: Snail.Utilities
nav_order: 8
---

> 源码 `src/Snail.Utilities/Common/Extensions/ObjectExtensions.cs` · 1 个公开类型 / 8 个公开成员 · [返回包目录](../../README.html)

---

## 类 `ObjectExtensions`

> 命名空间 `Snail.Utilities.Common.Extensions` · 定义于第 7 行

```csharp
public static class ObjectExtensions
```

Object扩展；针对所有类型

### 方法

#### `AsJson`

```csharp
public static string AsJson<T>(this T obj, in JsonSerializerSettings? serializerSettings = null)
```

将对象序列化JSON字符串

- 类型参数 `T`
- `obj`
- `serializerSettings`：JSON序列化配置，默认null

#### `AsJson`

```csharp
public static string AsJson<T>(this T obj, in bool ignoreNullValue)
```

将对象序列化JSON字符串

- 类型参数 `T`
- `obj`
- `ignoreNullValue`：是否忽略null值，为true时，若key对应value为null，则忽略掉

#### `AsJsonCopy`

```csharp
public static T AsJsonCopy<T>(this T obj) => obj.AsJson().As<T>()
```

基于JSON序列化进行对象复制

1、先将对象JSOn序列化，然后再反序列化

- 类型参数 `T`
- `obj`

#### `AddTo`

```csharp
public static T AddTo<T>(this T obj, IList<T> list)
```

将数据追加到列表中

- 类型参数 `T`
- `obj`
- `list`

**返回**：当前对象；方便链式调用

#### `InsertTo`

```csharp
public static T InsertTo<T>(this T obj, IList<T> list)
```

将数据插入到列表中索引0位置

- 类型参数 `T`
- `obj`
- `list`

#### `AsList`

```csharp
public static List<T> AsList<T>(this T obj) => [obj]
```

构建一个`List{T}`对象，并把当前obj加入集合中

1、解决到处 new `List{String}` { str }的问题

- 类型参数 `T`
- `obj`

#### `RemoveFrom`

```csharp
public static T RemoveFrom<T>(this T obj, IList<T> list)
```

从`list`中移除`obj`

- 类型参数 `T`
- `obj`
- `list`

**返回**：当前对象；方便链式调用

#### `TryDispose`

```csharp
public static void TryDispose(this object obj)
```

尝试进行对象销毁。
1、若对象实现了IDisposable接口，则调用其Dispose方法

- `obj`

---
