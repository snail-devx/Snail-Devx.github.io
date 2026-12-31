---
layout: default
title: ValidateAspectAttribute
parent: "General / Attributes"
ancestor: Snail.Aspect
nav_order: 3
---

> 源码 `src/Snail.Aspect/General/Attributes/ValidateAspectAttribute.cs` · 1 个公开类型 / 0 个公开成员 · [返回包目录](../../README.html)

---

## 类 `ValidateAspectAttribute`

> 命名空间 `Snail.Aspect.General.Attributes` · 定义于第 12 行

```csharp
public sealed class ValidateAspectAttribute : Attribute
```

特性标签：标记此类有方法需要走验证逻辑

1、验证方法参数的有效性、验证字段属性的有效性

2、配合`RequiredAttribute`等参数标记自动生成验证代码

3、若类型中的方法参数为【`TYPENAME_IValidatable`】类型，则自动执行Validate()方法

---
