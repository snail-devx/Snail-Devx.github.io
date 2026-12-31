---
layout: default
title: SendLogDescriptor
parent: "Web / DataModels"
ancestor: Snail
nav_order: 2
---

> 源码 `src/Snail/Web/DataModels/SendLogDescriptor.cs` · 1 个公开类型 / 4 个公开成员 · [返回包目录](../../README.html)

---

## 类 `SendLogDescriptor`

> 命名空间 `Snail.Web.DataModels` · 定义于第 9 行

```csharp
public sealed class SendLogDescriptor : IdLogDescriptor
```

HTTP请求发送日志描述器

在启用网络追踪时；强制给日志加上日志Id值

### 构造方法

| 名称 | 签名 | 说明 |
| --- | --- | --- |
| `SendLogDescriptor` | `public SendLogDescriptor(bool isForce) : base(isForce) { }` | 构造方法 |

**`SendLogDescriptor` 补充说明**

- `isForce`

### 属性

| 名称 | 签名 | 说明 |
| --- | --- | --- |
| `ServerOptions` | `public required string? ServerOptions { init; get; }` | 请求服务器地址配置选项 |
| `HttpMethod` | `public required string HttpMethod { init; get; }` | 请求方法 |
| `Headers` | `public Dictionary<string, string?>? Headers { init; get; }` | 请求Headers |

---
