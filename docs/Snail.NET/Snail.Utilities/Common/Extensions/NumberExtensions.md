---
layout: default
title: NumberExtensions
parent: "Common / Extensions"
ancestor: Snail.Utilities
nav_order: 7
---

> 源码 `src/Snail.Utilities/Common/Extensions/NumberExtensions.cs` · 1 个公开类型 / 4 个公开成员 · [返回包目录](../../README.html)

---

## 类 `NumberExtensions`

> 命名空间 `Snail.Utilities.Common.Extensions` · 定义于第 6 行

```csharp
public static class NumberExtensions
```

数值相关扩展方法

### 方法

#### `AsEnum`

```csharp
public TEnum AsEnum<TEnum>() where TEnum : struct, Enum
```

将Int值转换成指定枚举值

1、若转换失败，则报错

- 类型参数 `TEnum`

#### `IsEnum`

```csharp
public bool IsEnum<TEnum>() where TEnum : struct, Enum
```

Int值是否是指定类型枚举

- 类型参数 `TEnum`

#### `IsEnum`

```csharp
public bool IsEnum<TEnum>(out TEnum @enum) where TEnum : struct, Enum
```

Int值是否是指定类型枚举

- 类型参数 `TEnum`
- `enum`：out参数；若不是有效枚举，则返回默认值0

#### `AsString`

```csharp
public string AsString(int precision)
```

转换成字符串

1、保留小数位数

2、四舍五入,小数位不足时补0

- `precision`

---
