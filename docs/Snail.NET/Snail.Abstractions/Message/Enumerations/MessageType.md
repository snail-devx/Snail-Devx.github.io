---
layout: default
title: MessageType
parent: "Message / Enumerations"
ancestor: Snail.Abstractions
nav_order: 1
---

> 源码 `src/Snail.Abstractions/Message/Enumerations/MessageType.cs` · 1 个公开类型 / 2 个公开成员 · [返回包目录](../../README.html)

---

## 枚举 `MessageType`

> 命名空间 `Snail.Abstractions.Message.Enumerations` · 定义于第 6 行

```csharp
public enum MessageType
```

枚举：消息类型

### 枚举值

| 名称 | 签名 | 说明 |
| --- | --- | --- |
| `MQ` | `MQ = 10` | 队列消息 1、消息只会推送给一个接收者 2、参照RabbitMQ的Direct消息 |
| `PubSub` | `PubSub = 20` | 发布订阅消息 1、消息会推送给所有接收者 2、参照RabbitMQ的Fanout消息 |

---
