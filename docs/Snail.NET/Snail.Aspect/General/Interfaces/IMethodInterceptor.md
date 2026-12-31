---
layout: default
title: IMethodInterceptor
parent: "General / Interfaces"
ancestor: Snail.Aspect
nav_order: 1
---

> 源码 `src/Snail.Aspect/General/Interfaces/IMethodInterceptor.cs` · 1 个公开类型 / 0 个公开成员 · [返回包目录](../../README.html)

---

## 接口 `IMethodInterceptor`

> 命名空间 `Snail.Aspect.General.Interfaces` · 定义于第 11 行

```csharp
public interface IMethodInterceptor
```

接口：方法拦截器，实现此接口的类型下的方法运行时自动进行方法拦截

1、配合`MethodAspectAttribute`实现对有`IMethodInterceptor`接口的类型进行切面注入

---
