---
layout: default
title: ErrorCodeException
parent: "ErrorCode / Exceptions"
ancestor: Snail.Abstractions
nav_order: 1
---

> 源码 `src/Snail.Abstractions/ErrorCode/Exceptions/ErrorCodeException.cs` · 1 个公开类型 / 3 个公开成员 · [返回包目录](../../README.html)

---

## 类 `ErrorCodeException`

> 命名空间 `Snail.Abstractions.ErrorCode.Exceptions` · 定义于第 8 行

```csharp
public sealed class ErrorCodeException : Exception
```

错误编码异常

### 构造方法

| 名称 | 签名 | 说明 |
| --- | --- | --- |
| `ErrorCodeException` | `public ErrorCodeException(IErrorCode error) : base(null)` | 构造方法 |

**`ErrorCodeException` 补充说明**

- `error`

### 属性

| 名称 | 签名 | 说明 |
| --- | --- | --- |
| `Message` | `public override string Message => $"{ErrorCode.Code};{ErrorCode.Message}"` | 异常消息 |

### 字段

| 名称 | 签名 | 说明 |
| --- | --- | --- |
| `ErrorCode` | `public readonly IErrorCode ErrorCode` | 错误编码对象 |

---
