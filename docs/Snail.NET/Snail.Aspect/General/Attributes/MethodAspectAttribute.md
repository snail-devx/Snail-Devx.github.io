---
layout: default
title: MethodAspectAttribute
parent: "General / Attributes"
ancestor: Snail.Aspect
nav_order: 1
---

> 源码 `src/Snail.Aspect/General/Attributes/MethodAspectAttribute.cs` · 1 个公开类型 / 1 个公开成员 · [返回包目录](../../README.html)

---

## 类 `MethodAspectAttribute`

> 命名空间 `Snail.Aspect.General.Attributes` · 定义于第 12 行

```csharp
public sealed class MethodAspectAttribute : Attribute
```

特性标签：标记此类、接口需要进行方法面向切面编程

1、有此标记的class、interface方法进行自动重写，拦截方法调用

2、结合`Interceptor`在运行时实现方法拦截，并调用此句柄

3、仅拦截实例方法（可override实例方法，接口方法），不拦截静态方法

### 属性

| 名称 | 签名 | 说明 |
| --- | --- | --- |
| `Interceptor` | `public required string Interceptor { init; get; } }` | 方法拦截器 1、必传；实现`IMethodInterceptor`的类型依赖注入Key值 |

---
