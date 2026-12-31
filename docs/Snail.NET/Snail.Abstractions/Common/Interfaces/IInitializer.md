---
layout: default
title: IInitializer
parent: "Common / Interfaces"
ancestor: Snail.Abstractions
nav_order: 3
---

> 源码 `src/Snail.Abstractions/Common/Interfaces/IInitializer.cs` · 1 个公开类型 / 0 个公开成员 · [返回包目录](../../README.html)

---

## 接口 `IInitializer`

> 命名空间 `Snail.Abstractions.Common.Interfaces` · 定义于第 8 行

```csharp
public interface IInitializer<T>
```

接口约束：初始化器

1、作为基础接口存在，满足Message、Http等组件初始化配置需求

2、如Message、Http等在管理器实例构建时，执行初始化器，固化中间件逻辑等

---
