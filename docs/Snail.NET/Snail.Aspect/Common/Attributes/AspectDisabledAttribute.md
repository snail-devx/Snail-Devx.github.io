---
layout: default
title: AspectDisabledAttribute
parent: "Common / Attributes"
ancestor: Snail.Aspect
nav_order: 2
---

> 源码 `src/Snail.Aspect/Common/Attributes/AspectDisabledAttribute.cs` · 1 个公开类型 / 0 个公开成员 · [返回包目录](../../README.html)

---

## 类 `AspectDisabledAttribute`

> 命名空间 `Snail.Aspect.Common.Attributes` · 定义于第 11 行

```csharp
public sealed class AspectDisabledAttribute : Attribute
```

特性标签：标记此类、接口、方法在代码分析时，禁用面向切面相关功能逻辑

1、用在类、接口上时，进行切面编程源码生成时，禁止此类型下所有方法的自动实现

2、用在方法上时，进行切面编程源码生成时，禁止此方法的自动实现

---
