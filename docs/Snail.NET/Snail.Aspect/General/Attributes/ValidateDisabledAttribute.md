---
layout: default
title: ValidateDisabledAttribute
parent: "General / Attributes"
ancestor: Snail.Aspect
nav_order: 4
---

> 源码 `src/Snail.Aspect/General/Attributes/ValidateDisabledAttribute.cs` · 1 个公开类型 / 0 个公开成员 · [返回包目录](../../README.html)

---

## 类 `ValidateDisabledAttribute`

> 命名空间 `Snail.Aspect.General.Attributes` · 定义于第 11 行

```csharp
public class ValidateDisabledAttribute : Attribute
```

特性标签：禁止验证切面

1、有此标记的方法，`ValidateSyntaxMiddleware`在生成重写代码时，会忽略此方法

2、某些方法参数传入了实现`TYPENAME_IValidatable`接口的方法，但不需要验证时，使用此特性标签标记。如private、static方法

---
