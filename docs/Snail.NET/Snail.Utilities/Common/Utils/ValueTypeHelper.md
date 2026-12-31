---
layout: default
title: ValueTypeHelper
parent: "Common / Utils"
ancestor: Snail.Utilities
nav_order: 9
---

> 源码 `src/Snail.Utilities/Common/Utils/ValueTypeHelper.cs` · 1 个公开类型 / 6 个公开成员 · [返回包目录](../../README.html)

---

## 类 `ValueTypeHelper`

> 命名空间 `Snail.Utilities.Common.Utils` · 定义于第 7 行

```csharp
public static class ValueTypeHelper
```

值类型助手类：如bool、int、、、

### 方法

#### `ThrowIfTrue`

```csharp
public static bool ThrowIfTrue(bool value, string? message = null, [CallerArgumentExpression(nameof(value))] string? paramName = null)
```

【布尔】值为true时抛出异常

- `value`：要判断的数据
- `message`：异常消息，根据需要自己传递
- `paramName`：参数名，外部默认null即可，内部自动转换
- 异常 `ArgumentException`：`value`为true时抛出

**返回**：不抛出异常时返回`value`自身，方便做链式调用

#### `ThrowIfTrue`

```csharp
public static void ThrowIfTrue(bool? value, string? message = null, [CallerArgumentExpression(nameof(value))] string? paramName = null)
```

【布尔】值为true时抛出异常

- `value`：要判断的数据
- `message`：异常消息，根据需要自己传递
- `paramName`：参数名，外部默认null即可，内部自动转换
- 异常 `ArgumentException`：`value`为true时抛出

#### `ThrowIfNotTrue`

```csharp
public static void ThrowIfNotTrue(bool? value, string? message = null, [CallerArgumentExpression(nameof(value))] string? paramName = null)
```

【布尔】值不为true时抛出异常

- `value`：要判断的数据
- `message`：异常消息，根据需要自己传递
- `paramName`：参数名，外部默认null即可，内部自动转换
- 异常 `ArgumentException`：`value`为null或者false时抛出

#### `ThrowIfFalse`

```csharp
public static bool ThrowIfFalse(bool value, string? message = null, [CallerArgumentExpression(nameof(value))] string? paramName = null)
```

【布尔】值为false时抛出异常

- `value`：要判断的数据
- `message`：异常消息，根据需要自己传递
- `paramName`：参数名，外部默认null即可，内部自动转换
- 异常 `ArgumentException`：`value`为false时抛出

**返回**：不抛出异常时返回`value`自身，方便做链式调用

#### `ThrowIfFalse`

```csharp
public static void ThrowIfFalse(bool? value, string? message = null, [CallerArgumentExpression(nameof(value))] string? paramName = null)
```

【布尔】值为false时抛出异常

- `value`：要判断的数据
- `message`：异常消息，根据需要自己传递
- `paramName`：参数名，外部默认null即可，内部自动转换
- 异常 `ArgumentException`：`value`为false时抛出

#### `ThrowIfNotFalse`

```csharp
public static void ThrowIfNotFalse(bool? value, string? message = null, [CallerArgumentExpression(nameof(value))] string? paramName = null)
```

【布尔】值不为false时抛出异常

- `value`：要判断的数据
- `message`：异常消息，根据需要自己传递
- `paramName`：参数名，外部默认null即可，内部自动转换
- 异常 `ArgumentException`：`value`为null或者true时抛出

---
