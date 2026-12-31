---
layout: default
title: FactoryProxy
parent: Components
ancestor: Snail.RabbitMQ
nav_order: 3
---

> 源码 `src/Snail.RabbitMQ/Components/FactoryProxy.cs` · 1 个公开类型 / 3 个公开成员 · [返回包目录](../README.html)

---

## 类 `FactoryProxy`

> 命名空间 `Snail.RabbitMQ.Components` · 定义于第 10 行

```csharp
public sealed class FactoryProxy
```

RabbitMQ链接工厂代理

### 构造方法

| 名称 | 签名 | 说明 |
| --- | --- | --- |
| `FactoryProxy` | `public FactoryProxy(IConnectionFactory factory)` | 构造方法 |

### 方法

#### `GetFactory`

```csharp
public static FactoryProxy GetFactory(string serverAddress)
```

获取RabbitMQ链接工厂

- `serverAddress`

#### `GetChanel`

```csharp
public async Task<ChannelProxy> GetChanel(bool isSend, Action<string, string> connError)
```

获取信道

- `isSend`：是发送消息吗
- `connError`：RabbitMQ链接错误时的回调委托

---
