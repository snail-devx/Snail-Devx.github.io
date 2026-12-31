---
layout: default
title: CacheAttribute
parent: "Distribution / Attributes"
ancestor: Snail.Abstractions
nav_order: 1
---

> 源码 `src/Snail.Abstractions/Distribution/Attributes/CacheAttribute.cs` · 1 个公开类型 / 1 个公开成员 · [返回包目录](../../README.html)

---

## 类 `CacheAttribute`

> 命名空间 `Snail.Abstractions.Distribution.Attributes` · 定义于第 7 行

```csharp
public sealed class CacheAttribute : Attribute
```

特性标签：分布式缓存配置选项

### 属性

| 名称 | 签名 | 说明 |
| --- | --- | --- |
| `Type` | `public Type? Type { init; get; } }` | 缓存自定义类型；构建缓存时的类型名称 1、用于优化缓存，多个类型公用一个缓存 |

---
