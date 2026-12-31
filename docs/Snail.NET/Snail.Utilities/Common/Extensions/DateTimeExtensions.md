---
layout: default
title: DateTimeExtensions
parent: "Common / Extensions"
ancestor: Snail.Utilities
nav_order: 3
---

> 源码 `src/Snail.Utilities/Common/Extensions/DateTimeExtensions.cs` · 1 个公开类型 / 12 个公开成员 · [返回包目录](../../README.html)

---

## 类 `DateTimeExtensions`

> 命名空间 `Snail.Utilities.Common.Extensions` · 定义于第 7 行

```csharp
public static class DateTimeExtensions
```

日期时间扩展

**说明 / 注意事项**

只扩展用到的，不做全量扩展，日期时间格式字符串太多，没有意义

### 字段

| 名称 | 签名 | 说明 |
| --- | --- | --- |
| `FMT_DATETIME` | `public const string FMT_DATETIME = "yyyy-MM-dd HH:mm:ss"` | 格式化：日期时间 |
| `FMT_DATETIME_ISO` | `public const string FMT_DATETIME_ISO = "yyyy'-'MM'-'dd'T'HH':'mm':'ss.FFFFFFFK"` | 格式化：日期时间ISO格式 |
| `FMT_DATE` | `public const string FMT_DATE = "yyyy-MM-dd"` | 格式化：日期 |
| `FMT_TIME` | `public const string FMT_TIME = "HH:mm:ss"` | 格式化：时间 |

**`FMT_DATETIME_ISO` 补充说明**

**说明 / 注意事项**

从Newtonsoft.Json程序集IsoDateTimeConverter类中DefaultDateTimeFormat逼常量copy过来的

### 方法

#### `AsDateTimeString`

```csharp
public string AsDateTimeString(bool toUniversalTime = false)
```

转换成日期时间字符串

1、强制格式：`FMT_DATETIME`

- `toUniversalTime`：是否先转成UTC时间

#### `AsDateString`

```csharp
public string AsDateString(bool toUniversalTime = false)
```

转换成日期字符串

1、强制格式：`FMT_DATE`

- `toUniversalTime`：是否先转成UTC时间

#### `AsTimeString`

```csharp
public string AsTimeString(bool toUniversalTime = false)
```

转换成时间字符串

1、强制格式：`FMT_TIME`

- `toUniversalTime`：是否先转成UTC时间

#### `AsIsoDateTimeString`

```csharp
public string AsIsoDateTimeString(bool toUniversalTime = false)
```

转换成ISO8601日期字符串

1、强制格式：`FMT_DATETIME_ISO`

- `toUniversalTime`：是否先转成UTC时间

#### `AsDateTimeString`

```csharp
public string AsDateTimeString(bool toUniversalTime = false)
```

转换成日期时间字符串

1、强制格式：`FMT_DATETIME`

2、若为null则返回String.Empty

- `toUniversalTime`：是否先转成UTC时间

#### `AsDateString`

```csharp
public string AsDateString(bool toUniversalTime = false)
```

转换成日期字符串

1、强制格式：`FMT_DATE`

2、若为null则返回String.Empty

- `toUniversalTime`：是否先转成UTC时间

#### `AsTimeString`

```csharp
public string AsTimeString(bool toUniversalTime = false)
```

转换成时间字符串

1、强制格式：`FMT_TIME`

2、若为null则返回String.Empty

- `toUniversalTime`：是否先转成UTC时间

#### `AsIsoDateTimeString`

```csharp
public string AsIsoDateTimeString(bool toUniversalTime = false)
```

转换成ISO8601日期字符串

1、强制格式：`FMT_DATETIME_ISO`

2、若为null则返回String.Empty

- `toUniversalTime`：是否先转成UTC时间

---
