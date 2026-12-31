---
layout: default
title: ExpireAttribute
parent: "Distribution / Attributes"
ancestor: Snail.Aspect
nav_order: 4
---

> 源码 `src/Snail.Aspect/Distribution/Attributes/ExpireAttribute.cs` · 1 个公开类型 / 1 个公开成员 · [返回包目录](../../README.html)

---

## 类 `ExpireAttribute`

> 命名空间 `Snail.Aspect.Distribution.Attributes` · 定义于第 11 行

```csharp
public sealed class ExpireAttribute : Attribute
```

特性标签：过期时间配置

1、配合`CacheMethodAttribute`/`CacheMethodAttribute{T}`使用时；指定添加缓存时的过期时间

2、配合`LockMethodAttribute`使用时，指定并发锁的过期时间

### 属性

| 名称 | 签名 | 说明 |
| --- | --- | --- |
| `Seconds` | `public int Seconds { init; get; } }` | 多少秒后过期 |

---
