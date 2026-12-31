---
layout: default
title: SpanExtensions
parent: "Common / Extensions"
ancestor: Snail.Utilities
nav_order: 10
---

> 源码 `src/Snail.Utilities/Common/Extensions/SpanExtensions.cs` · 1 个公开类型 / 10 个公开成员 · [返回包目录](../../README.html)

---

## 类 `SpanExtensions`

> 命名空间 `Snail.Utilities.Common.Extensions` · 定义于第 5 行

```csharp
public static class SpanExtensions
```

`Span{T}`、`ReadOnlySpan{T}`类型扩展方法

### 方法

#### `Any`

```csharp
public static bool Any<T>(this Span<T> span, Predicate<T>? predicate = null)
```

是否有符合条件的任意值

- 类型参数 `T`
- `span`
- `predicate`：断言，传null则第一个；否则匹配符合条件的第一个

**返回**：存在符合条件数据，返回true；否则false

#### `FirstOrDefault`

```csharp
public static T? FirstOrDefault<T>(this Span<T> span, Predicate<T>? predicate = null)
```

取符合条件的第一个值

- 类型参数 `T`
- `span`
- `predicate`

#### `LastOrDefault`

```csharp
public static T? LastOrDefault<T>(this Span<T> span, Predicate<T>? predicate = null)
```

取符合条件的最后一个值

- 类型参数 `T`
- `span`
- `predicate`

#### `ForEach`

```csharp
public static Span<T> ForEach<T>(this Span<T> span, Action<T> each)
```

遍历；不可中断循环

- 类型参数 `T`
- `span`
- `each`

#### `ForEach`

```csharp
public static Span<T> ForEach<T>(this Span<T> span, Action<int, T> each)
```

遍历；不可中断循环

- 类型参数 `T`
- `span`
- `each`

#### `Any`

```csharp
public static bool Any<T>(this ReadOnlySpan<T> span, Predicate<T>? predicate = null)
```

是否有符合条件的任意值

- 类型参数 `T`
- `span`
- `predicate`：断言，传null则第一个；否则匹配符合条件的第一个

**返回**：存在符合条件数据，返回true；否则false

#### `FirstOrDefault`

```csharp
public static T? FirstOrDefault<T>(this ReadOnlySpan<T> span, Predicate<T>? predicate = null)
```

取符合条件的第一个值

- 类型参数 `T`
- `span`
- `predicate`

#### `LastOrDefault`

```csharp
public static T? LastOrDefault<T>(this ReadOnlySpan<T> span, Predicate<T>? predicate = null)
```

取符合条件的最后一个值

- 类型参数 `T`
- `span`
- `predicate`

#### `ForEach`

```csharp
public static ReadOnlySpan<T> ForEach<T>(this ReadOnlySpan<T> span, Action<T> each)
```

遍历；不可中断循环

- 类型参数 `T`
- `span`
- `each`

#### `ForEach`

```csharp
public static ReadOnlySpan<T> ForEach<T>(this ReadOnlySpan<T> span, Action<int, T> each)
```

遍历；不可中断循环

- 类型参数 `T`
- `span`
- `each`

---
