---
layout: default
title: MessageProvider
parent: Snail.RabbitMQ
ancestor: Snail.RabbitMQ
nav_order: 3
---

> 源码 `src/Snail.RabbitMQ/MessageProvider.cs` · 1 个公开类型 / 14 个公开成员 · [返回包目录](README.html)

---

## 类 `MessageProvider`

> 命名空间 `Snail.RabbitMQ` · 定义于第 24 行

```csharp
public class MessageProvider : IMessageProvider
```

`IMessageProvider` 消息提供程序RabbitMQ实现

**说明 / 注意事项**

作为默认实现类，并提供命名实现

### 构造方法

| 名称 | 签名 | 说明 |
| --- | --- | --- |
| `MessageProvider` | `public MessageProvider(IDIManager di)` | 构造方法 |

### 属性

| 名称 | 签名 | 说明 |
| --- | --- | --- |
| `App` | `protected IApplication App { init; get; } = null!` | 应用程序实例 |
| `Manager` | `protected RabbitManager Manager { init; get; } = null!` | RabbitMQ管理器 |
| `Serializer` | `protected IMessageSerializer Serializer { private init; get; }` | 消息序列化器 |

### 字段

| 名称 | 签名 | 说明 |
| --- | --- | --- |
| `KEY_CompressionType` | `protected const string KEY_CompressionType = "compression.type"` | Key值：压缩类型 |

### 方法

#### `Send`

```csharp
async Task<bool> IMessageProvider.Send<T>(MessageType type, T message, ISendOptions options, IServerOptions server)
```

发送消息

- `type`：消息类型：如mq、pubsub
- `message`：发送的消息数据
- `options`：消息相关信息描述器，如消息名称、路由、队列、交换机等信息
- `server`：消息服务器地址：消息发送哪里

**返回**：处理使用成功，成功返回true，否则返回false

#### `Receive`

```csharp
async Task<bool> IMessageProvider.Receive<T>(MessageType type, Func<T, Task<bool>> receiver, IReceiveOptions options, IServerOptions server)
```

接收消息

- `type`：消息类型：如mq、pubsub
- `receiver`：消息接收器；用于处理具体消息；接收到消息后，执行此委托
- `options`：消息相关信息描述器，如消息名称、路由、队列、交换机、重视次数等信息
- `server`：消息服务器地址：接收的消息来自哪里

**返回**：消息接收器注册成功，返回true；否则返回false

#### `GetExchange`

```csharp
protected virtual string GetExchange(IMessageOptions options)
```

获取交换机名称

**说明 / 注意事项**

开发环境下，加【机器名】后缀，做到区分分发

- `options`

#### `GetRouting`

```csharp
protected virtual string GetRouting(IMessageOptions options)
```

获取路由名称

**说明 / 注意事项**

开发环境下，加【机器名】后缀，做到区分分发

- `options`

#### `GetQueue`

```csharp
protected virtual string GetQueue(IReceiveOptions options)
```

获取队列名称

**说明 / 注意事项**

开发环境下，加【机器名】后缀，做到区分分发

- `options`

#### `DeclareExchange`

```csharp
protected virtual async Task<string> DeclareExchange(IChannel channel, MessageType type, IMessageOptions options)
```

定义交换机

- `channel`
- `type`
- `options`

#### `DeclareQueue`

```csharp
protected virtual async Task<string> DeclareQueue(IChannel channel, MessageType type, IReceiveOptions options)
```

定义队列

- `channel`
- `type`
- `options`

**返回**：队列名称

#### `Compress`

```csharp
protected virtual byte[] Compress(in byte[] body, out string format)
```

压缩消息数据

- `body`
- `format`：使用的压缩格式

#### `Decompress`

```csharp
protected virtual byte[] Decompress(in byte[] body, in string format)
```

解压缩消息数据

- `body`
- `format`：压缩格式

---
