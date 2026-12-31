---
layout: default
title: SendOptions
parent: "Message / DataModels"
ancestor: Snail.Abstractions
nav_order: 3
---

> 源码 `src/Snail.Abstractions/Message/DataModels/SendOptions.cs` · 1 个公开类型 / 4 个公开成员 · [返回包目录](../../README.html)

---

## 类 `SendOptions`

> 命名空间 `Snail.Abstractions.Message.DataModels` · 定义于第 7 行

```csharp
public sealed class SendOptions : ISendOptions
```

发送消息配置选项

### 属性

| 名称 | 签名 | 说明 |
| --- | --- | --- |
| `Exchange` | `public string? Exchange { init; get; }` | 消息交换机名称 |
| `Routing` | `public string? Routing { init; get; }` | 消息交换机和队列之间的路由 |
| `Compressible` | `public bool Compressible { init; get; }` | 是否压缩发送的消息 1、为true时，使用LZ进行消息数据压缩 |
| `DisableMiddleware` | `public bool DisableMiddleware { init; get; } }` | 进行消息处理时，禁用消息中间件 1、为true时，发送/接收消息时不执行配置好的消息中间件 2、满足在一些特定业务场景下，无需中间件处理消息，直接原生对接消息服务器 |

---
