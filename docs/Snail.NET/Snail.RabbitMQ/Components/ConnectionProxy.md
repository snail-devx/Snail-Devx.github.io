---
layout: default
title: ConnectionProxy
parent: Components
ancestor: Snail.RabbitMQ
nav_order: 2
---

> 源码 `src/Snail.RabbitMQ/Components/ConnectionProxy.cs` · 1 个公开类型 / 4 个公开成员 · [返回包目录](../README.html)

---

## 类 `ConnectionProxy`

> 命名空间 `Snail.RabbitMQ.Components` · 定义于第 13 行

```csharp
public sealed class ConnectionProxy : PoolableObject<IConnection>, IPoolable
```

RabbitMQ链接代理类

### 构造方法

| 名称 | 签名 | 说明 |
| --- | --- | --- |
| `ConnectionProxy` | `public ConnectionProxy(IConnection connection) : base(connection)` | 构造方法 |

### 事件

| 名称 | 签名 | 说明 |
| --- | --- | --- |
| `OnError` | `public event Action<string, string>? OnError` | 事件：连接异常时触发；回调参数：事件标题和异常详细信息 |

### 方法

#### `GetChannel`

```csharp
public async Task<ChannelProxy?> GetChannel()
```

获取信道

#### `Dispose`

```csharp
protected override void Dispose(bool disposing)
```

销毁对象

- `disposing`

---
