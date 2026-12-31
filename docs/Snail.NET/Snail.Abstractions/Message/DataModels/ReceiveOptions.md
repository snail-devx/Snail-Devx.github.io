---
layout: default
title: ReceiveOptions
parent: "Message / DataModels"
ancestor: Snail.Abstractions
nav_order: 2
---

> 源码 `src/Snail.Abstractions/Message/DataModels/ReceiveOptions.cs` · 1 个公开类型 / 6 个公开成员 · [返回包目录](../../README.html)

---

## 类 `ReceiveOptions`

> 命名空间 `Snail.Abstractions.Message.DataModels` · 定义于第 7 行

```csharp
public sealed class ReceiveOptions : IReceiveOptions
```

消息接收配置选项

### 属性

| 名称 | 签名 | 说明 |
| --- | --- | --- |
| `Exchange` | `public string? Exchange { init; get; }` | 消息交换机名称 |
| `Routing` | `public string? Routing { init; get; }` | 消息交换机和队列之间的路由 |
| `Queue` | `public required string Queue { init; get; }` | 接收消息的队列名称 |
| `Attempt` | `public int Attempt { init; get; }` | 接收消息的尝试次数 1、接收方发生异常后，尝试多少次后仍失败，则强制确认，避免消息堆积 2、<= 0 不自动确认；直到处理成功 |
| `Concurrent` | `public int Concurrent { init; get; }` | 消息接收器并发数量 1、当前接收器从`Queue`接收消息的并发量 2、大于1时生效，合理设置，提高消息消费效率 |
| `DisableMiddleware` | `public bool DisableMiddleware { init; get; } }` | 进行消息处理时，禁用消息中间件 1、为true时，发送/接收消息时不执行配置好的消息中间件 2、满足在一些特定业务场景下，无需中间件处理消息，直接原生对接消息服务器 |

---
