---
layout: default
title: ChannelProxy
parent: Components
ancestor: Snail.RabbitMQ
nav_order: 1
---

> 源码 `src/Snail.RabbitMQ/Components/ChannelProxy.cs` · 1 个公开类型 / 3 个公开成员 · [返回包目录](../README.html)

---

## 类 `ChannelProxy`

> 命名空间 `Snail.RabbitMQ.Components` · 定义于第 11 行

```csharp
public sealed class ChannelProxy : PoolableObject<IChannel>, IPoolable
```

RabbitMQ信道代理器

### 构造方法

| 名称 | 签名 | 说明 |
| --- | --- | --- |
| `ChannelProxy` | `public ChannelProxy(IChannel channel) : base(channel)` | 默认无参构造方法 |

### 事件

| 名称 | 签名 | 说明 |
| --- | --- | --- |
| `OnError` | `public event Action<string, string>? OnError` | 事件：信道发生异常时；回调参数：事件标题和异常详细信息 |

### 方法

#### `Dispose`

```csharp
protected override void Dispose(bool disposing)
```

对象释放

- `disposing`

---
