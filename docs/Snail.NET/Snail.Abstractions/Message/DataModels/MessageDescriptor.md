---
layout: default
title: MessageDescriptor
parent: "Message / DataModels"
ancestor: Snail.Abstractions
nav_order: 1
---

> 源码 `src/Snail.Abstractions/Message/DataModels/MessageDescriptor.cs` · 1 个公开类型 / 5 个公开成员 · [返回包目录](../../README.html)

---

## 类 `MessageDescriptor`

> 命名空间 `Snail.Abstractions.Message.DataModels` · 定义于第 9 行

```csharp
public class MessageDescriptor
```

消息描述器

1、描述发送和接收到的消息数据信息

### 构造方法

| 名称 | 签名 | 说明 |
| --- | --- | --- |
| `MessageDescriptor` | `public MessageDescriptor() { }` | 默认无参构造方法 |

### 属性

| 名称 | 签名 | 说明 |
| --- | --- | --- |
| `Name` | `public required string Name { init; get; }` | 消息名称 需要和注册时消息名称对应上 |
| `Data` | `public string? Data { init; get; }` | JSON序列化后消息数据 |
| `Context` | `public IDictionary<string, string>? Context { set; get; }` | 消息上下文附加的上下文数据 |

### 方法

#### `As`

```csharp
public T? As<T>()
```

JSON反序列化消息数据

- 类型参数 `T`

---
