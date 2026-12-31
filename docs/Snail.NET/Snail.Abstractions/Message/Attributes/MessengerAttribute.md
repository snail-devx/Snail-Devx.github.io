---
layout: default
title: MessengerAttribute
parent: "Message / Attributes"
ancestor: Snail.Abstractions
nav_order: 2
---

> 源码 `src/Snail.Abstractions/Message/Attributes/MessengerAttribute.cs` · 1 个公开类型 / 0 个公开成员 · [返回包目录](../../README.html)

---

## 类 `MessengerAttribute`

> 命名空间 `Snail.Abstractions.Message.Attributes` · 定义于第 13 行

```csharp
public sealed class MessengerAttribute : AccessorAttribute<IMessenger, IMessageProvider>
```

特性标签：消息信差 注入器

1、用于依赖注入自动构建`IMessenger`实例

2、配置`IMessageProvider`参数注入Key，动态构建实例作为`IMessenger`构造方法参数值传入

3、暂时不集成服务器地址配置选项参数注入

---
