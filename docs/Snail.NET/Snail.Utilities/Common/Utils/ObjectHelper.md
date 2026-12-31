---
layout: default
title: ObjectHelper
parent: "Common / Utils"
ancestor: Snail.Utilities
nav_order: 5
---

> 源码 `src/Snail.Utilities/Common/Utils/ObjectHelper.cs` · 1 个公开类型 / 2 个公开成员 · [返回包目录](../../README.html)

---

## 类 `ObjectHelper`

> 命名空间 `Snail.Utilities.Common.Utils` · 定义于第 7 行

```csharp
public static class ObjectHelper
```

`object`或者T相关助手类

### 方法

#### `ThrowIfNull`

```csharp
public static T ThrowIfNull<T>(T? value, string? message = null, [CallerArgumentExpression(nameof(value))] string? paramName = null)
```

【对象】为null时抛出异常

- 类型参数 `T`
- `value`：要判断的数据
- `message`：异常消息，根据需要自己传递
- `paramName`：参数名，外部默认null即可，内部自动转换
- 异常 `ArgumentNullException`：`value`为null时抛出

**返回**：不抛出异常时返回`value`自身，方便做链式调用

#### `ThrowIfNotNull`

```csharp
public static void ThrowIfNotNull<T>(T? value, string? message = null, [CallerArgumentExpression(nameof(value))] string? paramName = null)
```

【对象】非null时抛出异常

- 类型参数 `T`
- `value`：要判断的数据
- `message`：异常消息，根据需要自己传递
- `paramName`：参数名，外部默认null即可，内部自动转换
- 异常 `ArgumentException`：`value`非null时抛出

---
