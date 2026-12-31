---
layout: default
title: ListHelper
parent: "Collections / Utils"
ancestor: Snail.Utilities
nav_order: 3
---

> 源码 `src/Snail.Utilities/Collections/Utils/ListHelper.cs` · 1 个公开类型 / 5 个公开成员 · [返回包目录](../../README.html)

---

## 类 `ListHelper`

> 命名空间 `Snail.Utilities.Collections.Utils` · 定义于第 8 行

```csharp
public static class ListHelper
```

`IList{T}`助手类

### 方法

#### `ThrowIfNullOrEmpty`

```csharp
public static IList<T> ThrowIfNullOrEmpty<T>(IList<T>? value, string? message = null, [CallerArgumentExpression(nameof(value))] string? paramName = null)
```

【列表】为null或者空时抛出异常

- 类型参数 `T`
- `value`：要判断的数据
- `message`：异常消息，根据需要自己传递
- `paramName`：参数名，外部默认null即可，内部自动转换
- 异常 `ArgumentNullException`：`value`为null或者空时抛出

**返回**：不抛出异常时返回`value`自身，方便做链式调用

#### `ThrowIfNotNullOrEmpty`

```csharp
public static void ThrowIfNotNullOrEmpty<T>(IList<T>? value, string? message = null, [CallerArgumentExpression(nameof(value))] string? paramName = null)
```

【列表】非null且非空时抛出异常

- 类型参数 `T`
- `value`：要判断的数据
- `message`：异常消息，根据需要自己传递
- `paramName`：参数名，外部默认null即可，内部自动转换
- 异常 `ArgumentException`：`value`长度大于0时抛出

#### `ThrowIfHasNull`

```csharp
public static IList<T> ThrowIfHasNull<T>(IList<T?>? value, string? message = $"has null element list", [CallerArgumentExpression(nameof(value))] string? paramName = null)
```

【列表】有null值时抛出异常

- 类型参数 `T`
- `value`：要判断的数据
- `message`：异常消息，根据需要自己传递
- `paramName`：参数名，外部默认null即可，内部自动转换
- 异常 `ArgumentNullException`：`value`包含null值时

**返回**：不抛出异常时返回`value`自身，方便做链式调用

#### `IsNullOrEmpty`

```csharp
public static bool IsNullOrEmpty<T>([NotNullWhen(false)] IList<T>? value)
```

【列表】是null或者空

- 类型参数 `T`
- `value`

#### `IsNotNullOrEmpty`

```csharp
public static bool IsNotNullOrEmpty<T>([NotNullWhen(true)] IList<T>? value)
```

【列表】非null且非空

- 类型参数 `T`
- `value`

---
