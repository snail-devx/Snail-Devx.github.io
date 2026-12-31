---
layout: default
title: ReceiverProxy
parent: Components
ancestor: Snail.RabbitMQ
nav_order: 4
---

> 源码 `src/Snail.RabbitMQ/Components/ReceiverProxy.cs` · 1 个公开类型 / 2 个公开成员 · [返回包目录](../README.html)

---

## 类 `ReceiverProxy`

> 命名空间 `Snail.RabbitMQ.Components` · 定义于第 9 行

```csharp
public sealed class ReceiverProxy<T>
```

消息接收器代理

### 构造方法

| 名称 | 签名 | 说明 |
| --- | --- | --- |
| `ReceiverProxy` | `public ReceiverProxy(int attempt, Func<T, Task<bool>> receiver)` | 构造方法 |

**`ReceiverProxy` 补充说明**

- `attempt`：接收消息的尝试次数 1、接收方发生异常后，尝试多少次后仍失败，则强制确认，避免消息堆积 2、<= 0 不自动确认；直到处理成功
- `receiver`

### 方法

#### `OnReceive`

```csharp
public async Task<bool> OnReceive(T message)
```

接收消息

- `message`

---
