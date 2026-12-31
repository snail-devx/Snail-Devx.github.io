---
layout: default
title: ReceiveDelegate
parent: "Message / Delegates"
ancestor: Snail.Abstractions
nav_order: 1
---

> 源码 `src/Snail.Abstractions/Message/Delegates/ReceiveDelegate.cs` · 1 个公开类型 / 0 个公开成员 · [返回包目录](../../README.html)

---

## 委托 `ReceiveDelegate`

> 命名空间 `Snail.Abstractions.Message.Delegates` · 定义于第 16 行

```csharp
public delegate Task<bool> ReceiveDelegate(MessageType type, MessageDescriptor message, IReceiveOptions options, IServerOptions server)
```

消息委托：接收消息

- `type`：消息类型：如mq、pubsub
- `message`：接收/发送的消息数据
- `options`：消息相关信息描述器，如消息名称、路由、队列、交换机，重视次数等信息
- `server`：消息服务器地址：接收的消息来自哪里

**返回**：处理使用成功，成功返回true，否则返回false

---
