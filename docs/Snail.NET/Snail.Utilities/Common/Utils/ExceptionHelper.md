---
layout: default
title: ExceptionHelper
parent: "Common / Utils"
ancestor: Snail.Utilities
nav_order: 4
---

> 源码 `src/Snail.Utilities/Common/Utils/ExceptionHelper.cs` · 1 个公开类型 / 8 个公开成员 · [返回包目录](../../README.html)

---

## 类 `ExceptionHelper`

> 命名空间 `Snail.Utilities.Common.Utils` · 定义于第 7 行

```csharp
public static class ExceptionHelper
```

`Exception`助手类

### 方法

#### `TryThrow`

```csharp
public static void TryThrow(Exception? ex)
```

`ex`非空时，抛出异常

- `ex`

#### `ThrowIf`

```csharp
public static void ThrowIf(bool condition, Exception ex)
```

条件成立时，抛出异常

- `condition`
- `ex`

#### `ThrowIf`

```csharp
public static void ThrowIf(bool condition, string? message = null, [CallerArgumentExpression("condition")] string? paramName = null)
```

值为true时抛出异常

- `condition`
- `message`
- `paramName`：参数名，外部默认null即可，内部自动转换
- 异常 `ArgumentException`

#### `ThrowIf`

```csharp
public static void ThrowIf(bool? condition, string? message = null, [CallerArgumentExpression("condition")] string? paramName = null)
```

值为true时抛出异常

- `condition`
- `message`
- `paramName`：参数名，外部默认null即可，内部自动转换
- 异常 `ArgumentException`

#### `ThrowIfNotTrue`

```csharp
public static void ThrowIfNotTrue(bool? condition, string? message = null, [CallerArgumentExpression("condition")] string? paramName = null)
```

值不为null/false时抛出异常：

- `condition`
- `message`
- `paramName`：参数名，外部默认null即可，内部自动转换
- 异常 `ArgumentException`

#### `ThrowIfFalse`

```csharp
public static void ThrowIfFalse(bool condition, string? message = null, [CallerArgumentExpression("condition")] string? paramName = null)
```

值为false时抛出异常

- `condition`
- `message`
- `paramName`：参数名，外部默认null即可，内部自动转换
- 异常 `ArgumentException`

#### `ThrowIfFalse`

```csharp
public static void ThrowIfFalse(bool? condition, string? message = null, [CallerArgumentExpression("condition")] string? paramName = null)
```

值为false时抛出异常

- `condition`
- `message`
- `paramName`：参数名，外部默认null即可，内部自动转换
- 异常 `ArgumentException`

#### `ThrowIfNotFalse`

```csharp
public static void ThrowIfNotFalse(bool? condition, string? message = null, [CallerArgumentExpression("condition")] string? paramName = null)
```

值不为null/true时抛出异常：

- `condition`
- `message`
- `paramName`：参数名，外部默认null即可，内部自动转换
- 异常 `ArgumentException`

---
