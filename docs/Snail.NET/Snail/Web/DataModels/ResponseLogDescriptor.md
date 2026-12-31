---
layout: default
title: ResponseLogDescriptor
parent: "Web / DataModels"
ancestor: Snail
nav_order: 1
---

> 源码 `src/Snail/Web/DataModels/ResponseLogDescriptor.cs` · 1 个公开类型 / 3 个公开成员 · [返回包目录](../../README.html)

---

## 类 `ResponseLogDescriptor`

> 命名空间 `Snail.Web.DataModels` · 定义于第 8 行

```csharp
public sealed class ResponseLogDescriptor : LogDescriptor, IPerformance
```

Http请求响应日志

### 构造方法

| 名称 | 签名 | 说明 |
| --- | --- | --- |
| `ResponseLogDescriptor` | `public ResponseLogDescriptor() : base()` | 构造方法 |

### 属性

| 名称 | 签名 | 说明 |
| --- | --- | --- |
| `Headers` | `public Dictionary<string, string?>? Headers { init; get; }` | 响应Headers |
| `Performance` | `public long? Performance { init; get; }` | 请求耗时毫秒 |

---
