---
layout: default
title: MessageManagerExtensions
parent: "Message / Extensions"
ancestor: Snail.Abstractions
nav_order: 2
---

> 源码 `src/Snail.Abstractions/Message/Extensions/MessageManagerExtensions.cs` · 1 个公开类型 / 12 个公开成员 · [返回包目录](../../README.html)

---

## 类 `MessageManagerExtensions`

> 命名空间 `Snail.Abstractions.Message.Extensions` · 定义于第 12 行

```csharp
public static class MessageManagerExtensions
```

`IMessageManager`扩展方法

### 方法

#### `Use`

```csharp
public static IMessageManager Use(this IMessageManager manager, IMessageMiddleware middleware)
```

使用消息中间件；监听和接收

- `manager`
- `middleware`

#### `Use`

```csharp
public static IMessageManager Use(this IMessageManager manager, string? name, IMessageMiddleware middleware)
```

使用消息中间件；监听和接收

- `manager`
- `name`：中间件名称
- `middleware`

#### `Use`

```csharp
public static IMessageManager Use(this IMessageManager manager, ISendMiddleware middleware)
```

使用【发送消息】中间件

- `manager`
- `middleware`

#### `Use`

```csharp
public static IMessageManager Use(this IMessageManager manager, string? name, ISendMiddleware middleware)
```

使用【发送消息】中间件

- `manager`
- `name`：中间件名称
- `middleware`

#### `Use`

```csharp
public static IMessageManager Use(this IMessageManager manager, Action<MessageType, MessageDescriptor, ISendOptions, IServerOptions> middleware)
```

使用【发送消息】中间件

- `manager`
- `middleware`

#### `Use`

```csharp
public static IMessageManager Use(this IMessageManager manager, string? name, Action<MessageType, MessageDescriptor, ISendOptions, IServerOptions> middleware)
```

使用【发送消息】中间件

- `manager`
- `name`：中间件名称
- `middleware`

#### `Use`

```csharp
public static IMessageManager Use(this IMessageManager manager, Func<SendDelegate, SendDelegate> middleware)
```

使用【发送消息】中间件

- `manager`
- `middleware`

#### `Use`

```csharp
public static IMessageManager Use(this IMessageManager manager, IReceiveMiddleware middleware)
```

使用【接收消息】中间件

- `manager`
- `middleware`

#### `Use`

```csharp
public static IMessageManager Use(this IMessageManager manager, string? name, IReceiveMiddleware middleware)
```

使用【接收消息】中间件

- `manager`
- `name`
- `middleware`

#### `Use`

```csharp
public static IMessageManager Use(this IMessageManager manager, Action<MessageType, MessageDescriptor, IReceiveOptions, IServerOptions> middleware)
```

使用【接收消息】中间件

- `manager`
- `middleware`

#### `Use`

```csharp
public static IMessageManager Use(this IMessageManager manager, string? name, Action<MessageType, MessageDescriptor, IReceiveOptions, IServerOptions> middleware)
```

使用【接收消息】中间件

- `manager`
- `name`：中间件名称
- `middleware`

#### `Use`

```csharp
public static IMessageManager Use(this IMessageManager manager, Func<ReceiveDelegate, ReceiveDelegate> middleware)
```

使用【接收消息】中间件

- `manager`
- `middleware`

---
