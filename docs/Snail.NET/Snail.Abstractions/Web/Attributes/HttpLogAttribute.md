---
layout: default
title: HttpLogAttribute
parent: "Web / Attributes"
ancestor: Snail.Abstractions
nav_order: 1
---

> 源码 `src/Snail.Abstractions/Web/Attributes/HttpLogAttribute.cs` · 1 个公开类型 / 4 个公开成员 · [返回包目录](../../README.html)

---

## 类 `HttpLogAttribute`

> 命名空间 `Snail.Abstractions.Web.Attributes` · 定义于第 9 行

```csharp
public sealed class HttpLogAttribute : Attribute
```

特性标签；HTTP请求日志特性标签

1、调用方需要特定控制日志记录数据时，在Func、Action、Method上加上此标签

2、使用此标签前，需要先启用日志中间件

### 属性

| 名称 | 签名 | 说明 |
| --- | --- | --- |
| `Disabled` | `public bool Disabled { init; get; }` | 使用禁用日志 为true时，内部不进行日志记录，即使报错也不记录 |
| `Send` | `public bool Send { init; get; } = true` | 是否记录发送数据 |
| `Response` | `public bool Response { init; get; } = true` | 是否记录请求结果数据 |
| `Performance` | `public bool Performance { init; get; } = true; }` | 是否记录性能日志：请求耗时 |

---
