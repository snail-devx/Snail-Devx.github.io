---
layout: default
title: ErrorCodeDescriptor
parent: DataModels
ancestor: Snail.WebApp
nav_order: 3
---

> 源码 `src/Snail.WebApp/DataModels/ErrorCodeDescriptor.cs` · 1 个公开类型 / 3 个公开成员 · [返回包目录](../README.html)

---

## 类 `ErrorCodeDetailDescriptor`

> 命名空间 `Snail.WebApp.DataModels` · 定义于第 10 行

```csharp
public class ErrorCodeDetailDescriptor : ErrorCodeDescriptor
```

错误异常详细信息描述器

代码具体异常信息

### 构造方法

| 名称 | 签名 | 说明 |
| --- | --- | --- |
| `ErrorCodeDetailDescriptor` | `public ErrorCodeDetailDescriptor(IErrorCode error) : base(error.Code, error.Message)` | 构造方法 |

**`ErrorCodeDetailDescriptor` 补充说明**

- `error`

### 属性

| 名称 | 签名 | 说明 |
| --- | --- | --- |
| `Type` | `public required string Type { init; get; }` | 异常类型：异常名称 |
| `Detail` | `public required string Detail { init; get; }` | 发生错误时的详细信息：`Message` 仅限内部使用，不开放给外部 将具体的错误信息记录出来返回，方便基于此做错误排查 |

---
