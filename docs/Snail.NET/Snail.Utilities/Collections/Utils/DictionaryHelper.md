---
layout: default
title: DictionaryHelper
parent: "Collections / Utils"
ancestor: Snail.Utilities
nav_order: 1
---

> 源码 `src/Snail.Utilities/Collections/Utils/DictionaryHelper.cs` · 1 个公开类型 / 4 个公开成员 · [返回包目录](../../README.html)

---

## 类 `DictionaryHelper`

> 命名空间 `Snail.Utilities.Collections.Utils` · 定义于第 8 行

```csharp
public static class DictionaryHelper
```

`IDictionary{TKey, TValue}`助手类

### 方法

#### `ThrowIfNullOrEmpty`

```csharp
public static IDictionary<TKey, TValue> ThrowIfNullOrEmpty<TKey, TValue>(IDictionary<TKey, TValue>? value, string? message = "cannot null or empty", [CallerArgumentExpression(nameof(value))] string? paramName = null)
```

【字典】为null或者空时抛出异常

- 类型参数 `TKey`
- 类型参数 `TValue`
- `value`：要判断的数据
- `message`：异常消息，根据需要自己传递
- `paramName`：参数名，外部默认null即可，内部自动转换
- 异常 `ArgumentNullException`：`value`为null或者空时抛出

**返回**：不抛出异常时返回`value`自身，方便做链式调用

#### `ThrowIfNotNullOrEmpty`

```csharp
public static void ThrowIfNotNullOrEmpty<TKey, TValue>(IDictionary<TKey, TValue>? value, string? message = null, [CallerArgumentExpression(nameof(value))] string? paramName = null)
```

【字典】非null且非空时抛出异常

- 类型参数 `TKey`
- 类型参数 `TValue`
- `value`：要判断的数据
- `message`：异常消息，根据需要自己传递
- `paramName`：参数名，外部默认null即可，内部自动转换
- 异常 `ArgumentException`：`value`长度大于0时抛出

#### `IsNullOrEmpty`

```csharp
public static bool IsNullOrEmpty<Tkey, TValue>([NotNullWhen(false)] IDictionary<Tkey, TValue>? value)
```

【字典】是null或者空

- 类型参数 `Tkey`
- 类型参数 `TValue`
- `value`

#### `IsNotNullOrEmpty`

```csharp
public static bool IsNotNullOrEmpty<Tkey, TValue>([NotNullWhen(true)] IDictionary<Tkey, TValue>? value)
```

【字典】非null且非空

- 类型参数 `Tkey`
- 类型参数 `TValue`
- `value`

---
