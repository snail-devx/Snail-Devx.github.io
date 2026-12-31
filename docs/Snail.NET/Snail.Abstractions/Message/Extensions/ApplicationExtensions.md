---
layout: default
title: ApplicationExtensions
parent: "Message / Extensions"
ancestor: Snail.Abstractions
nav_order: 1
---

> 源码 `src/Snail.Abstractions/Message/Extensions/ApplicationExtensions.cs` · 1 个公开类型 / 1 个公开成员 · [返回包目录](../../README.html)

---

## 类 `ApplicationExtensions`

> 命名空间 `Snail.Abstractions.Message.Extensions` · 定义于第 14 行

```csharp
public static class ApplicationExtensions
```

`Message`针对`IApplication`>的扩展方法

### 方法

#### `AddMessageService`

```csharp
public static IApplication AddMessageService(this IApplication app)
```

添加消息服务

1、自动扫描已有的消息接收组件，`ReceiverAttribute`/`MQReceiverAttribute`/`PubSubReceiverAttribute`

2、app运行时，自动启动扫描出的消息接收组件进行消息接收

- `app`

---
