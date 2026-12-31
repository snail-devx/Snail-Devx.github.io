---
layout: default
title: IMessageSerializer
parent: "Message / Interfaces"
ancestor: Snail.Abstractions
nav_order: 4
---

> 源码 `src/Snail.Abstractions/Message/Interfaces/IMessageSerializer.cs` · 1 个公开类型 / 0 个公开成员 · [返回包目录](../../README.html)

---

## 接口 `IMessageSerializer`

> 命名空间 `Snail.Abstractions.Message.Interfaces` · 定义于第 7 行

```csharp
public interface IMessageSerializer
```

接口约束：消息序列化器

1、发送消息前，进行消息序列化；接收消息时，进行消息发序列化

2、用于配合`IMessageProvider`使用，在Provider中处理消息时进行自定义处理

---
