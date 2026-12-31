---
layout: default
title: ErrorCodeManager
parent: ErrorCode
ancestor: Snail
nav_order: 1
---

> 源码 `src/Snail/ErrorCode/ErrorCodeManager.cs` · 1 个公开类型 / 3 个公开成员 · [返回包目录](../README.html)

---

## 类 `ErrorCodeManager`

> 命名空间 `Snail.ErrorCode` · 定义于第 16 行

```csharp
public sealed class ErrorCodeManager : IErrorCodeManager
```

错误编码管理器

### 构造方法

| 名称 | 签名 | 说明 |
| --- | --- | --- |
| `ErrorCodeManager` | `public ErrorCodeManager(IApplication app)` | 构造方法 |

### 方法

#### `Register`

```csharp
IErrorCodeManager IErrorCodeManager.Register(string? culture, params IList<IErrorCode> errors)
```

注册错误编码信息；确保`Code`唯一，重复注册以第一个为准

- `culture`：语言环境；传null则走默认zh-CN
- `errors`：错误编码集合

**返回**：管理器自身，方便链式调用

#### `Get`

```csharp
IErrorCode? IErrorCodeManager.Get(string? culture, string code)
```

根据错误编码信息，获取具体的错误信息对象

1、若自身`culture`找不到，则尝试从zh-CN查找

- `culture`：语言环境；传null则走默认zh-CN
- `code`：错误编码

**返回**：编码信息

---
