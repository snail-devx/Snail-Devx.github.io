---
layout: default
title: RunContextMiddleware
parent: "Message / Components"
ancestor: Snail
nav_order: 3
---

> 源码 `src/Snail/Message/Components/RunContextMiddleware.cs` · 1 个公开类型 / 4 个公开成员 · [返回包目录](../../README.html)

---

## 类 `RunContextMiddleware`

> 命名空间 `Snail.Message.Components` · 定义于第 13 行

```csharp
public class RunContextMiddleware : IMessageMiddleware
```

【运行时上下文】中间件

### 方法

#### `Send`

```csharp
Task<bool> ISendMiddleware.Send(MessageType type, MessageDescriptor message, ISendOptions options, IServerOptions server, SendDelegate next)
```

发送消息

- `type`：消息类型：如mq、pubsub
- `message`：发送的消息数据
- `options`：消息相关信息描述器，如消息名称、路由、队列、交换机等信息
- `server`：消息服务器地址消息发送哪里
- `next`：下一个消息处理委托

#### `Receive`

```csharp
Task<bool> IReceiveMiddleware.Receive(MessageType type, MessageDescriptor message, IReceiveOptions options, IServerOptions server, ReceiveDelegate next)
```

接收消息

- `type`：消息类型：如mq、pubsub
- `message`：发送的消息数据
- `options`：消息相关信息描述器，如消息名称、路由、队列、交换机等信息
- `server`：消息服务器地址：接收的消息来自哪里
- `next`：下一个消息处理委托

#### `InitializeSend`

```csharp
protected virtual void InitializeSend(MessageDescriptor message, RunContext context)
```

【发送消息】初始化上下文信息

- `message`：要发送的消息数据
- `context`：当前运行时上下文

#### `InitializeReceive`

```csharp
protected virtual void InitializeReceive(MessageDescriptor message, RunContext context)
```

【接收消息】初始化上下文信息

- `message`：接收到的消息数据
- `context`：全新的运行时上下文

---
