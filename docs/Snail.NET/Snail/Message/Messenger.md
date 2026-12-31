---
layout: default
title: Messenger
parent: Message
ancestor: Snail
nav_order: 4
---

> 源码 `src/Snail/Message/Messenger.cs` · 1 个公开类型 / 3 个公开成员 · [返回包目录](../README.html)

---

## 类 `Messenger`

> 命名空间 `Snail.Message` · 定义于第 16 行

```csharp
public sealed class Messenger : IMessenger
```

消息信差、负责进行消息的投递和派送

1、发送消息到指定的消息服务器

2、从指定消息服务器接收消息

### 构造方法

| 名称 | 签名 | 说明 |
| --- | --- | --- |
| `Messenger` | `public Messenger([Inject(Required = true)] IDIManager di, IServerOptions server, IMessageProvider? provider = null)` | 构造方法 |

**`Messenger` 补充说明**

- `di`
- `server`：消息服务器配置选项
- `provider`：消息提供程序，为nulll则采用默认的

### 方法

#### `Send`

```csharp
Task<bool> IMessenger.Send(MessageType type, MessageDescriptor message, ISendOptions options)
```

发送消息

- `type`：消息类型：mq、pubsub、、、
- `message`：消息描述器：
- `options`：消息相关信息描述器，如消息名称、路由、队列、交换机等信息

**返回**：发送成功，返回true；否则false

#### `Receive`

```csharp
Task<bool> IMessenger.Receive(MessageType type, Func<MessageDescriptor, Task<bool>> receiver, IReceiveOptions options)
```

接收消息

- `type`：消息类型：如mq、pubsub
- `receiver`：消息接收器；用于处理具体消息
- `options`：消息相关信息描述器，如消息名称、路由、队列、交换机、重视次数等信息

**返回**：消息接收器注册成功，返回true；否则返回false

---
