---
layout: default
title: ErrorCodeDescriptor
parent: "ErrorCode / DataModels"
ancestor: Snail.Abstractions
nav_order: 1
---

> 源码 `src/Snail.Abstractions/ErrorCode/DataModels/ErrorCodeDescriptor.cs` · 1 个公开类型 / 3 个公开成员 · [返回包目录](../../README.html)

---

## 类 `ErrorCodeDescriptor`

> 命名空间 `Snail.Abstractions.ErrorCode.DataModels` · 定义于第 8 行

```csharp
public class ErrorCodeDescriptor : IErrorCode
```

错误编码描述器

### 构造方法

| 名称 | 签名 | 说明 |
| --- | --- | --- |
| `ErrorCodeDescriptor` | `public ErrorCodeDescriptor(string code, string message)` | 构造方法 |

**`ErrorCodeDescriptor` 补充说明**

- `code`：错误编码
- `message`：具体错误消息

### 属性

| 名称 | 签名 | 说明 |
| --- | --- | --- |
| `Code` | `public string Code { set; get; }` | 错误编码 |
| `Message` | `public string Message { set; get; }` | 具体错误消息 |

---
