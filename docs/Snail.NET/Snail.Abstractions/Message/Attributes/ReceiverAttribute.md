---
layout: default
title: ReceiverAttribute
parent: "Message / Attributes"
ancestor: Snail.Abstractions
nav_order: 4
---

> 源码 `src/Snail.Abstractions/Message/Attributes/ReceiverAttribute.cs` · 1 个公开类型 / 7 个公开成员 · [返回包目录](../../README.html)

---

## 类 `ReceiverAttribute`

> 命名空间 `Snail.Abstractions.Message.Attributes` · 定义于第 14 行

```csharp
public sealed class ReceiverAttribute : Attribute, IReceiveOptions
```

特性标签：消息接收器

1、接收什么消息、消息重视、并发等配置

2、配合`ServerAttribute`标签，同步配置消息服务器地址

**说明 / 注意事项**

简化版接收器参照：`MQReceiverAttribute`和`PubSubReceiverAttribute`

### 属性

| 名称 | 签名 | 说明 |
| --- | --- | --- |
| `Type` | `public required MessageType Type { init; get; }` | 消息类型 |
| `Exchange` | `public string? Exchange { init; get; }` | 消息交换机名称 |
| `Routing` | `public string? Routing { init; get; }` | 消息交换机和队列之间的路由 |
| `Queue` | `public required string Queue { init; get; }` | 消息队列名称 |
| `Attempt` | `public int Attempt { init; get; }` | 接收消息的尝试次数 1、接收方发生异常后，尝试多少次后仍失败，则强制确认，避免消息堆积 2、== 0 失败则自动确认消费 3、<0 不自动确认 |
| `Concurrent` | `public int Concurrent { init; get; }` | 消息接收器并发数量 1、当前接收器从`Queue`接收消息的并发量 2、大于1时生效，合理设置，提高消息消费效率 |
| `DisableMiddleware` | `public bool DisableMiddleware { init; get; }` | 进行消息处理时，禁用消息中间件 1、为true时，发送/接收消息时不执行配置好的消息中间件 2、满足在一些特定业务场景下，无需中间件处理消息，直接原生对接消息服务器 |

---
