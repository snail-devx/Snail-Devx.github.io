---
layout: default
title: MessageSerializer
parent: "Message / Components"
ancestor: Snail
nav_order: 2
---

> 源码 `src/Snail/Message/Components/MessageSerializer.cs` · 1 个公开类型 / 2 个公开成员 · [返回包目录](../../README.html)

---

## 类 `MessageSerializer`

> 命名空间 `Snail.Message.Components` · 定义于第 8 行

```csharp
public class MessageSerializer : IMessageSerializer
```

默认的消息序列化器

### 方法

#### `Serialize`

```csharp
public virtual byte[] Serialize<T>(T message)
```

序列化消息

- 类型参数 `T`
- `message`

#### `Deserialize`

```csharp
public virtual T Deserialize<T>(byte[] body)
```

反序列化消息

- 类型参数 `T`
- `body`

---
