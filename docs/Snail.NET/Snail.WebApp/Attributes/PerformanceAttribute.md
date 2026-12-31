---
layout: default
title: PerformanceAttribute
parent: Attributes
ancestor: Snail.WebApp
nav_order: 6
---

> 源码 `src/Snail.WebApp/Attributes/PerformanceAttribute.cs` · 1 个公开类型 / 1 个公开成员 · [返回包目录](../README.html)

---

## 类 `PerformanceAttribute`

> 命名空间 `Snail.WebApp.Attributes` · 定义于第 9 行

```csharp
public class PerformanceAttribute : Attribute, IActionAttribute
```

特性标签：API性能追踪

### 属性

| 名称 | 签名 | 说明 |
| --- | --- | --- |
| `Disabled` | `public bool Disabled { init; get; } }` | 是否禁用性能追踪 1、为false时，在api进入时进行计时，api请求结束后停止计时 2、为true时，不启用性能追踪 |

---
