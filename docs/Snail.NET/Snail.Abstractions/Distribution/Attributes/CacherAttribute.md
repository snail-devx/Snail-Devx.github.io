---
layout: default
title: CacherAttribute
parent: "Distribution / Attributes"
ancestor: Snail.Abstractions
nav_order: 2
---

> 源码 `src/Snail.Abstractions/Distribution/Attributes/CacherAttribute.cs` · 1 个公开类型 / 0 个公开成员 · [返回包目录](../../README.html)

---

## 类 `CacherAttribute`

> 命名空间 `Snail.Abstractions.Distribution.Attributes` · 定义于第 13 行

```csharp
public sealed class CacherAttribute : AccessorAttribute<ICacher, ICacheProvider>
```

特性标签：分布式缓存 注入器

1、用于依赖注入自动构建`ICacher`实

2、配置`ICacheProvider`参数注入Key，动态构建实例作为`ICacher`构造方法参数值传入

3、暂时不集成服务器地址配置选项参数注入

---
