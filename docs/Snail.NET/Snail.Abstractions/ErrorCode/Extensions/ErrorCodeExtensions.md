---
layout: default
title: ErrorCodeExtensions
parent: "ErrorCode / Extensions"
ancestor: Snail.Abstractions
nav_order: 1
---

> 源码 `src/Snail.Abstractions/ErrorCode/Extensions/ErrorCodeExtensions.cs` · 1 个公开类型 / 5 个公开成员 · [返回包目录](../../README.html)

---

## 类 `ErrorCodeExtensions`

> 命名空间 `Snail.Abstractions.ErrorCode.Extensions` · 定义于第 9 行

```csharp
public static class ErrorCodeExtensions
```

`IErrorCodeManager`扩展方法

### 方法

#### `Register`

```csharp
public static IErrorCodeManager Register(this IErrorCodeManager manager, IList<IErrorCode> errors)
```

注册错误编码信息；若code重合则覆盖旧的

- `manager`
- `errors`：错误编码集合

**返回**：管理器自身，方便链式调用

#### `Get`

```csharp
public static IErrorCode? Get(this IErrorCodeManager manager, string code)
```

根据错误编码信息，获取具体的错误信息对象

1、从zh-CN查找

- `manager`
- `code`：错误编码

**返回**：编码信息

#### `GetRequired`

```csharp
public static IErrorCode GetRequired(this IErrorCodeManager manager, string code)
```

根据错误编码信息，获取具体的错误信息对象

1、从zh-CN查找

2、找不到报错

- `manager`
- `code`：错误编码

**返回**：编码信息

#### `GetRequired`

```csharp
public static IErrorCode GetRequired(this IErrorCodeManager manager, string? culture, string code)
```

根据错误编码信息，获取具体的错误信息对象

1、若自身`culture`找不到，则尝试从zh-CN查找

2、找不到报错

- `manager`
- `culture`：语言环境；传null则走默认zh-CN
- `code`：错误编码

**返回**：编码信息

#### `GetException`

```csharp
public static ErrorCodeException GetException(this IErrorCodeManager manager, string? culture, string code)
```

获取错误编码对应的异常对象

- `manager`
- `culture`：语言环境；传null则走默认zh-CN
- `code`：错误编码

---
