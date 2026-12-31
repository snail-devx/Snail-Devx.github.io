---
layout: default
title: HttpBodyAttribute
parent: "Web / Attributes"
ancestor: Snail.Aspect
nav_order: 2
---

> 源码 `src/Snail.Aspect/Web/Attributes/HttpBodyAttribute.cs` · 1 个公开类型 / 0 个公开成员 · [返回包目录](../../README.html)

---

## 类 `HttpBodyAttribute`

> 命名空间 `Snail.Aspect.Web.Attributes` · 定义于第 13 行

```csharp
public sealed class HttpBodyAttribute : Attribute
```

特性标签：标记参数是HTTP请求的提交数据

1、配合`HttpMethodAttribute`使用

2、一个方法中，只能有一个参数标记，多了报错

3、标记此属性的参数，会自动将参数进行json序列化；除非标记到`HttpContent`类型参数

---
