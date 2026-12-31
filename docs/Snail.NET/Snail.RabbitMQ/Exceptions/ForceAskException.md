---
layout: default
title: ForceAskException
parent: Exceptions
ancestor: Snail.RabbitMQ
nav_order: 1
---

> 源码 `src/Snail.RabbitMQ/Exceptions/ForceAskException.cs` · 1 个公开类型 / 1 个公开成员 · [返回包目录](../README.html)

---

## 类 `ForceAskException`

> 命名空间 `Snail.RabbitMQ.Exceptions` · 定义于第 8 行

```csharp
public class ForceAskException : Exception
```

强制应答异常

1、消息接收次数超过最大次数

2、消息接收客户端出错等情况

### 构造方法

| 名称 | 签名 | 说明 |
| --- | --- | --- |
| `ForceAskException` | `public ForceAskException(string reason, Exception? innerEx = null) : base(reason, innerEx)` | 构造方法 |

**`ForceAskException` 补充说明**

- `reason`：强制应答的原因
- `innerEx`

---
