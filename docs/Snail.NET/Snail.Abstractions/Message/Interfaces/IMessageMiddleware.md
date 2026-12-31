---
layout: default
title: IMessageMiddleware
parent: "Message / Interfaces"
ancestor: Snail.Abstractions
nav_order: 1
---

> 源码 `src/Snail.Abstractions/Message/Interfaces/IMessageMiddleware.cs` · 3 个公开类型 / 0 个公开成员 · [返回包目录](../../README.html)

---

## 接口 `ISendMiddleware`

> 命名空间 `Snail.Abstractions.Message.Interfaces` · 定义于第 11 行

```csharp
public interface ISendMiddleware
```

接口约束：发送消息中间件

---

## 接口 `IReceiveMiddleware`

> 命名空间 `Snail.Abstractions.Message.Interfaces` · 定义于第 27 行

```csharp
public interface IReceiveMiddleware
```

接口约束：接收消息中间件

---

## 接口 `IMessageMiddleware`

> 命名空间 `Snail.Abstractions.Message.Interfaces` · 定义于第 44 行

```csharp
public interface IMessageMiddleware : ISendMiddleware, IReceiveMiddleware
```

接口约束：消息中间件；发送+接收消息

---
