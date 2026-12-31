---
layout: default
title: MQReceiverAttribute
parent: "Message / Attributes"
ancestor: Snail.Abstractions
nav_order: 1
---

> 源码 `src/Snail.Abstractions/Message/Attributes/MQReceiverAttribute.cs` · 1 个公开类型 / 4 个公开成员 · [返回包目录](../../README.html)

---

## 类 `MQReceiverAttribute`

> 命名空间 `Snail.Abstractions.Message.Attributes` · 定义于第 17 行

```csharp
public sealed class MQReceiverAttribute : Attribute, IReceiveOptions
```

特性标签：【队列消息】消息接收器；

1、基于消息名称，自动创建队列名称，初始化交换机等信息

2、`ReceiverAttribute`简化版处理，减少配置量

3、配合`ServerAttribute`标签，同步配置消息服务器地址

**说明 / 注意事项**

默认处理：

1、交换机=空、路由=`_message`、队列名=`_message`

2、重视次数=3；并发=1

### 构造方法

| 名称 | 签名 | 说明 |
| --- | --- | --- |
| `MQReceiverAttribute` | `public MQReceiverAttribute(string message)` | 构造方法 |

**`MQReceiverAttribute` 补充说明**

- `message`：接收消息名称

### 属性

| 名称 | 签名 | 说明 |
| --- | --- | --- |
| `Attempt` | `public int Attempt { init; get; } = 3` | 接收消息的尝试次数 1、接收方发生异常后，尝试多少次后仍失败，则强制确认，避免消息堆积 2、<= 0 不自动确认；直到处理成功 |
| `Concurrent` | `public int Concurrent { init; get; } = 1` | 消息接收器并发数量 1、当前接收器从`Queue`接收消息的并发量 2、大于1时生效，合理设置，提高消息消费效率 |
| `DisableMiddleware` | `public bool DisableMiddleware { init; get; }` | 进行消息处理时，禁用消息中间件 1、为true时，发送/接收消息时不执行配置好的消息中间件 2、满足在一些特定业务场景下，无需中间件处理消息，直接原生对接消息服务器 |

---
