---
layout: default
title: EnumExtensions
parent: "Common / Extensions"
ancestor: Snail.Utilities
nav_order: 4
---

> 源码 `src/Snail.Utilities/Common/Extensions/EnumExtensions.cs` · 1 个公开类型 / 4 个公开成员 · [返回包目录](../../README.html)

---

## 类 `EnumExtensions`

> 命名空间 `Snail.Utilities.Common.Extensions` · 定义于第 7 行

```csharp
public static class EnumExtensions
```

枚举扩展方法

### 方法

#### `IsValid`

```csharp
public static bool IsValid<TEnum>(this TEnum @enum) where TEnum : struct, Enum
```

检测枚举值是否有效

- 类型参数 `TEnum`
- `enum`

#### `Check`

```csharp
public static void Check<TEnum>(this TEnum value, [CallerArgumentExpression("value")] string? exTitle = null) where TEnum : struct, Enum
```

检测枚举值是否有效，不在则抛出异常

**说明 / 注意事项**

组装的异常消息：“`exTitle`不是有效的[TEnum]枚举值：`value`”

- 类型参数 `TEnum`
- `value`：枚举值
- `exTitle`：异常标题

#### `AsString`

```csharp
public static string AsString(this Enum value)
```

获取枚举的字符串值
如枚举定义：Success=0；则返回Success

- `value`

#### `AsInt32`

```csharp
public static int AsInt32(this Enum value)
```

枚举转Int值
如枚举定义：Success=100；则返回100

- `value`

---
