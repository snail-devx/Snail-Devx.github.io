---
layout: default
title: TelemetryMiddleware
parent: "Message / Components"
ancestor: Snail
nav_order: 4
---

> 源码 `src/Snail/Message/Components/TelemetryMiddleware.cs` · 1 个公开类型 / 6 个公开成员 · [返回包目录](../../README.html)

---

## 类 `TelemetryMiddleware`

> 命名空间 `Snail.Message.Components` · 定义于第 22 行

```csharp
public class TelemetryMiddleware : IMessageMiddleware
```

消息遥测中间件

1、拦截消息处理，记录消息处理日志

2、发送请求时，附带标准遥测相关数据

### 属性

| 名称 | 签名 | 说明 |
| --- | --- | --- |
| `Logger` | `protected ILogger Logger { init; get; } = null!` | 日志记录器 |
| `IdGenerator` | `protected IIdGenerator IdGenerator { init; get; } = null!` | 主键Id生成器 |

### 方法

#### `Send`

```csharp
async Task<bool> ISendMiddleware.Send(MessageType type, MessageDescriptor message, ISendOptions options, IServerOptions server, SendDelegate next)
```

发送消息

- `type`：消息类型：如mq、pubsub
- `message`：发送的消息数据
- `options`：消息相关信息描述器，如消息名称、路由、队列、交换机等信息
- `server`：消息服务器地址消息发送哪里
- `next`：下一个消息处理委托

#### `Receive`

```csharp
async Task<bool> IReceiveMiddleware.Receive(MessageType type, MessageDescriptor message, IReceiveOptions options, IServerOptions server, ReceiveDelegate next)
```

接收消息

- `type`：消息类型：如mq、pubsub
- `message`：发送的消息数据
- `options`：消息相关信息描述器，如消息名称、路由、队列、交换机等信息
- `server`：消息服务器地址：接收的消息来自哪里
- `next`：下一个消息处理委托

#### `InitializeSend`

```csharp
protected virtual void InitializeSend(MessageDescriptor message, RunContext context, string parentSpanId)
```

【发送消息】初始化遥测追踪信息

- `message`：要发送的消息数据
- `context`：当前运行时上下文
- `parentSpanId`：当前父级操作Id

#### `InitializeReceive`

```csharp
protected virtual void InitializeReceive(MessageDescriptor message, RunContext context)
```

【接收消息】初始化遥测追踪信息

- `message`：接收到的消息数据
- `context`：全新的运行时上下文

---
