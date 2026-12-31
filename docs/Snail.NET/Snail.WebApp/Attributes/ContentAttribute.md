---
layout: default
title: ContentAttribute
parent: Attributes
ancestor: Snail.WebApp
nav_order: 3
---

> 源码 `src/Snail.WebApp/Attributes/ContentAttribute.cs` · 1 个公开类型 / 2 个公开成员 · [返回包目录](../README.html)

---

## 类 `ContentAttribute`

> 命名空间 `Snail.WebApp.Attributes` · 定义于第 10 行

```csharp
public class ContentAttribute : Attribute, IActionAttribute
```

API接收内容特性标签；配合完成请求content-type过滤

### 属性

| 名称 | 签名 | 说明 |
| --- | --- | --- |
| `Disabled` | `public bool Disabled { init; get; }` | 是否禁用 |
| `Allow` | `public ContentType Allow { init; get; } }` | 允许的content-type类型；支持多个“\|”拼接 |

---
