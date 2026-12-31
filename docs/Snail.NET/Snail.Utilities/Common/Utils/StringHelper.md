---
layout: default
title: StringHelper
parent: "Common / Utils"
ancestor: Snail.Utilities
nav_order: 6
---

> 源码 `src/Snail.Utilities/Common/Utils/StringHelper.cs` · 1 个公开类型 / 5 个公开成员 · [返回包目录](../../README.html)

---

## 类 `StringHelper`

> 命名空间 `Snail.Utilities.Common.Utils` · 定义于第 8 行

```csharp
public static class StringHelper
```

`string`助手类

### 方法

#### `ThrowIfNullOrEmpty`

```csharp
public static string ThrowIfNullOrEmpty(string? value, string? message = null, [CallerArgumentExpression(nameof(value))] string? paramName = null)
```

【字符串】为null或者空时抛出异常

- `value`：要判断的数据
- `message`：异常消息，根据需要自己传递
- `paramName`：参数名，外部默认null即可，内部自动转换
- 异常 `ArgumentNullException`：`value`为null或者空时抛出

**返回**：返回`value`自身，方便链式调用

#### `ThrowIfNotNullOrEmpty`

```csharp
public static void ThrowIfNotNullOrEmpty(string? value, string? message = null, [CallerArgumentExpression(nameof(value))] string? paramName = null)
```

【字符串】非null且非空时抛出异常

- `value`：要判断的数据
- `message`：异常消息，根据需要自己传递
- `paramName`：参数名，外部默认null即可，内部自动转换
- 异常 `ArgumentException`：`value`长度大于0时抛出

**返回**：非null时返回对象自身，方便做链式调用

#### `IsNullOrEmpty`

```csharp
public static bool IsNullOrEmpty([NotNullWhen(false)] string? value)
```

【字符串】是null或者空

- `value`

#### `IsNotNullOrEmpty`

```csharp
public static bool IsNotNullOrEmpty([NotNullWhen(true)] string? value)
```

【字符串】非null且非空

- `value`

#### `Default`

```csharp
public static string? Default(in string? str, in string? defaultStr)
```

【字符串】默认值：null或者空给默认值，否则保持原样输出

- `str`
- `defaultStr`

---
