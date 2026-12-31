---
layout: default
title: MessageInitializer
parent: "Message / Components"
ancestor: Snail
nav_order: 1
---

> 源码 `src/Snail/Message/Components/MessageInitializer.cs` · 1 个公开类型 / 3 个公开成员 · [返回包目录](../../README.html)

---

## 类 `MessageInitializer`

> 命名空间 `Snail.Message.Components` · 定义于第 12 行

```csharp
public class MessageInitializer : IInitializer<IMessageManager>
```

消息初始化器；用于进行`IMessageManager`实例初始化

### 属性

| 名称 | 签名 | 说明 |
| --- | --- | --- |
| `RunContextMiddleware` | `protected IMessageMiddleware RunContextMiddleware { init; get; } = null!` | 上下文插件 |
| `TelemetryMiddleware` | `protected IMessageMiddleware TelemetryMiddleware { init; get; } = null!` | 遥测追踪插件 |

### 方法

#### `Initialize`

```csharp
void IInitializer<IMessageManager>.Initialize(IMessageManager manager)
```

初始化消息

- `manager`：消息管理器

---
