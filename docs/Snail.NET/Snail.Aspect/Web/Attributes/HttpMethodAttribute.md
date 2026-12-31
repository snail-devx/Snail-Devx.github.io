---
layout: default
title: HttpMethodAttribute
parent: "Web / Attributes"
ancestor: Snail.Aspect
nav_order: 3
---

> 源码 `src/Snail.Aspect/Web/Attributes/HttpMethodAttribute.cs` · 1 个公开类型 / 2 个公开成员 · [返回包目录](../../README.html)

---

## 类 `HttpMethodAttribute`

> 命名空间 `Snail.Aspect.Web.Attributes` · 定义于第 11 行

```csharp
public sealed class HttpMethodAttribute : Attribute
```

特性标签：HTTP请求方法

1、标记此方法是发送Http请求，标注出具体的url地址和

2、配合`HttpAspectAttribute`使用

### 属性

| 名称 | 签名 | 说明 |
| --- | --- | --- |
| `Method` | `public Enumerations.HttpMethodType Method { init; get; } = Enumerations.HttpMethodType.Get` | 请求方法：Get、Post、、、 |
| `Url` | `public required string Url { init; get; } }` | 请求Url地址，目标服务器`HttpAspectAttribute` |

---
