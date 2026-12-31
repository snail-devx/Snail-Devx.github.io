---
layout: default
title: MessageManager
parent: Message
ancestor: Snail
nav_order: 3
---

> 源码 `src/Snail/Message/MessageManager.cs` · 1 个公开类型 / 5 个公开成员 · [返回包目录](../README.html)

---

## 类 `MessageManager`

> 命名空间 `Snail.Message` · 定义于第 11 行

```csharp
public sealed class MessageManager : IMessageManager
```

消息管理器

### 构造方法

| 名称 | 签名 | 说明 |
| --- | --- | --- |
| `MessageManager` | `public MessageManager([Inject(Required = true)] IDIManager di, IInitializer<IMessageManager>? initializer)` |  |

### 方法

#### `Use`

```csharp
IMessageManager IMessageManager.Use(string? name, Func<SendDelegate, SendDelegate> middleware)
```

使用【发送消息】中间件

- `name`
- `middleware`

#### `Build`

```csharp
SendDelegate IMessageManager.Build(SendDelegate start)
```

构建【发送消息】中间件执行委托

- `start`：入口委托；所有中间件都执行了，在执行此委托处理实际业务逻辑

**返回**：执行委托

#### `Use`

```csharp
IMessageManager IMessageManager.Use(string? name, Func<ReceiveDelegate, ReceiveDelegate> middleware)
```

使用【接收消息】中间件

- `name`：中间件名称；传入确切值，则会先查找同名中间件是否存在，若存在则替换到原先为止；否则始终追加
- `middleware`：中间件

**返回**：消息管理器自身，方便链式调用

#### `Build`

```csharp
ReceiveDelegate IMessageManager.Build(ReceiveDelegate start)
```

构建【接收消息】中间件执行委托

- `start`：入口委托；所有中间件都执行了，在执行此委托处理实际业务逻辑

**返回**：执行委托

---
