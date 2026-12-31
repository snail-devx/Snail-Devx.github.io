---
layout: default
title: MessageLogDescriptor
parent: "Message / DataModels"
ancestor: Snail
nav_order: 1
---

> 源码 `src/Snail/Message/DataModels/MessageLogDescriptor.cs` · 2 个公开类型 / 4 个公开成员 · [返回包目录](../../README.html)

---

## 类 `MessageSendLogDescriptor`

> 命名空间 `Snail.Message.DataModels` · 定义于第 12 行

```csharp
public sealed class MessageSendLogDescriptor(bool isForce) : LogDescriptor(isForce), IIdentifiable
```

消息发送日志描述器

**说明 / 注意事项**

构造方法

- `isForce`

### 属性

| 名称 | 签名 | 说明 |
| --- | --- | --- |
| `Id` | `public required string Id { get; init; }` | 日志操作Id值 |
| `ServerOptions` | `public required string ServerOptions { get; init; }` | 消息发送方服务器 |

---

## 类 `MessageReceiveLogDescriptor`

> 命名空间 `Snail.Message.DataModels` · 定义于第 29 行

```csharp
public sealed class MessageReceiveLogDescriptor : LogDescriptor, IPerformance
```

消息接收日志描述器

### 属性

| 名称 | 签名 | 说明 |
| --- | --- | --- |
| `ServerOptions` | `public required string ServerOptions { get; init; }` | 接收的消息来自哪里 |
| `Performance` | `public long? Performance { set; get; } }` | 请求耗时毫秒 |

---
