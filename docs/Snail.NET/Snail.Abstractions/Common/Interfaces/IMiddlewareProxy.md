---
layout: default
title: IMiddlewareProxy
parent: "Common / Interfaces"
ancestor: Snail.Abstractions
nav_order: 4
---

> 源码 `src/Snail.Abstractions/Common/Interfaces/IMiddlewareProxy.cs` · 1 个公开类型 / 0 个公开成员 · [返回包目录](../../README.html)

---

## 接口 `IMiddlewareProxy`

> 命名空间 `Snail.Abstractions.Common.Interfaces` · 定义于第 9 行

```csharp
public interface IMiddlewareProxy<Middleware> where Middleware : Delegate
```

接口约束：中间件代理器

1、实现洋葱模型，管道式编程

2、支持Name命名，用于固话顺序使用

- 类型参数 `Middleware`：中间件委托对象

---
