---
layout: default
title: MessengerExtensions
parent: "Message / Extensions"
ancestor: Snail.Abstractions
nav_order: 4
---

> 源码 `src/Snail.Abstractions/Message/Extensions/MessengerExtensions.cs` · 1 个公开类型 / 2 个公开成员 · [返回包目录](../../README.html)

---

## 类 `MessengerExtensions`

> 命名空间 `Snail.Abstractions.Message.Extensions` · 定义于第 11 行

```csharp
public static class MessengerExtensions
```

`IMessenger`扩展方法

### 方法

#### `Send`

```csharp
public static Task<bool> Send<T>(this IMessenger messenger, MessageType type, string message, T? data, IDictionary<string, string>? context = null, bool compressible = false, bool disableMiddleware = false)
```

发送消息：`IMessageOptions`基于`message`做默认构建

1、简化操作逻辑，贴合我之前的使用习惯

2、MQ消息：发送到默认交换机，路由为`message`

3、PubSub消息：发送到`message`交换机，路由为空

- 类型参数 `T`
- `messenger`
- `type`：消息类型
- `message`：消息名称；基于此自动构建`IMessageOptions`
- `data`：消息附带数据
- `context`：消息附带上下文
- `compressible`：是否压缩消息数据，默认不压缩
- `disableMiddleware`：进行消息处理时，禁用消息中间件

#### `Receive`

```csharp
public static Task<bool> Receive(this IMessenger messenger, MessageType type, string? name, string message, Func<MessageDescriptor, Task<bool>> receiver, bool disableMiddleware = false)
```

接收消息：`IReceiveOptions`基于`message`和`name`做默认构建

1、简化操作逻辑，贴合我之前的使用习惯；自动重视3次，并发1

2、MQ消息：从到默认交换机接收数据，路由为`message`，队列名`message`

3、PubSub消息：从`message`交换机接收数据，路由为空,队列名`message`+`name`组合，确保唯一；

- `messenger`
- `type`：消息类型
- `name`：接收器名称；PubSub时必传，和`message`合并构建`Queue`
- `message`：消息名称；基于此自动构建`IMessageOptions`
- `receiver`：消息处理委托
- `disableMiddleware`：进行消息处理时，禁用消息中间件

---
