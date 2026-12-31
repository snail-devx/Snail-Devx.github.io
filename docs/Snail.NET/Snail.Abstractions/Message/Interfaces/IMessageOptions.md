---
layout: default
title: IMessageOptions
parent: "Message / Interfaces"
ancestor: Snail.Abstractions
nav_order: 2
---

> 源码 `src/Snail.Abstractions/Message/Interfaces/IMessageOptions.cs` · 1 个公开类型 / 0 个公开成员 · [返回包目录](../../README.html)

---

## 接口 `IMessageOptions`

> 命名空间 `Snail.Abstractions.Message.Interfaces` · 定义于第 8 行

```csharp
public interface IMessageOptions
```

接口约束：消息配置选项
1、参照RabbitMQ机制提取的配置选项；约束队列、路由等相关信息
2、根据具体的`IMessageProvider`实现类不同，配置选项不一定都生效

---
