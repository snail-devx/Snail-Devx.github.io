---
layout: default
title: StringExtensions
parent: "Common / Extensions"
ancestor: Snail.Utilities
nav_order: 11
---

> 源码 `src/Snail.Utilities/Common/Extensions/StringExtensions.cs` · 1 个公开类型 / 22 个公开成员 · [返回包目录](../../README.html)

---

## 类 `StringExtensions`

> 命名空间 `Snail.Utilities.Common.Extensions` · 定义于第 11 行

```csharp
public static class StringExtensions
```

`string`的扩展方法

### 方法

#### `IsEqual`

```csharp
public static bool IsEqual(this string str, string? other, bool ignoreCase = false)
```

两个字符串是否相等

- `str`
- `other`
- `ignoreCase`：是否忽略大小写

#### `NotEqual`

```csharp
public static bool NotEqual(this string str, string? other, bool ignoreCase = false)
```

两个字符串是否不相等

- `str`
- `other`
- `ignoreCase`：是否忽略大小写

#### `Any`

```csharp
public static bool Any(this string str)
```

字符串是否有值

1、不是null、不是空字符串

2、直接使用自身类型属性判断；不用.Any

- `str`

#### `As`

```csharp
public static T As<T>(this string str, JsonSerializerSettings? settings = null)
```

类型反序列化；使用`DeserializeObject{T}`完成

- 类型参数 `T`
- `str`
- `settings`：json序列化配置

#### `TryAs`

```csharp
public static bool TryAs<T>(this string str, out T? value, JsonSerializerSettings? settings = null)
```

尝试进行类型反序列化

- 类型参数 `T`
- `str`
- `value`
- `settings`：json序列化配置

#### `AsRegex`

```csharp
public static Regex? AsRegex(this string? str, in RegexOptions options = RegexOptions.None, in bool needEscape = false)
```

将字符串转换成正则表达式

- `str`：正则表达式字符串，确保非null、空，否则构建返回null
- `options`：正则匹配选项
- `needEscape`：是否需要调用`Escape`做编码

**返回**：`str`为null、空时返回null；否则为正则表达式

#### `AsEnum`

```csharp
public static TEnum AsEnum<TEnum>(this string str, in bool ignoreCase = false) where TEnum : struct, Enum
```

将字符串转换成指定枚举值
若转换失败，则报错

- 类型参数 `TEnum`
- `str`：要转换的字符串，确保在枚举定义的Key中
- `ignoreCase`：是否忽略大小写

#### `IsEnum`

```csharp
public static bool IsEnum<TEnum>(this string str) where TEnum : struct, Enum
```

字符串是否是指定类型枚举

- 类型参数 `TEnum`
- `str`

#### `IsEnum`

```csharp
public static bool IsEnum<TEnum>(this string str, out TEnum value) where TEnum : struct, Enum
```

字符串是否是指定类型枚举

- 类型参数 `TEnum`
- `str`：要转换的字符串，确保在枚举定义的Key中
- `value`：out参数；若不是有效枚举，则返回默认值0

#### `AsBytes`

```csharp
public static byte[] AsBytes(this string str, Encoding? encoding = null)
```

将字符串转换成Byte数组

- `str`：要转成Byte[]的字符串
- `encoding`：默认UTF8编码

#### `AsMD5`

```csharp
public static string AsMD5(this string str, in bool needStrikethrough = false)
```

对字符串进行MD5运算

- `str`
- `needStrikethrough`：是否需要md5值的中划线

#### `AsBase64Encode`

```csharp
public static string AsBase64Encode(this string str, in Base64FormattingOptions options = Base64FormattingOptions.None)
```

Base64编码

- `str`
- `options`：是否在其输出中插入换行符；默认不插入

#### `AsBase64Decode`

```csharp
public static string AsBase64Decode(this string str)
```

Base64解码

- `str`

#### `AsBase64UrlEncode`

```csharp
public static string AsBase64UrlEncode(this string? str)
```

Base64Url编码

- `str`
- 异常 `ArgumentNullException`

#### `AsUrlEncode`

```csharp
public static string AsUrlEncode(this string str)
```

URL编码

- `str`

#### `AsUrlDecode`

```csharp
public static string AsUrlDecode(this string str)
```

URL解码

- `str`

#### `AsInt32`

```csharp
public static int? AsInt32(this string str)
```

字符串转Int32值

- `str`

**返回**：转换成功返回具体值，否则返回null

#### `AsInt64`

```csharp
public static long? AsInt64(this string str)
```

字符串转Int64值

- `str`

**返回**：转换成功返回具体值，否则返回null

#### `AsDouble`

```csharp
public static double? AsDouble(this string str)
```

字符串转Double值

- `str`

**返回**：转换成功返回具体值，否则返回null

#### `AsDecimal`

```csharp
public static decimal? AsDecimal(this string str)
```

字符串转Decimal

- `str`

**返回**：转换成功返回具体值，否则返回null

#### `AsDateTime`

```csharp
public static DateTime? AsDateTime(this string str)
```

字符串转日期时间

- `str`

#### `Ellipsis`

```csharp
public static string Ellipsis(this string str, int maxLength)
```

对超出长度的文本部分做省略号处理

- `str`
- `maxLength`：最大长度，超过此长度的文本使用“...”替换

---
