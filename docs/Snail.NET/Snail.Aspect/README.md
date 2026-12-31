---
layout: default
title: Snail.Aspect
parent: Snail.NET
nav_order: 4
has_toc: false
---

# Snail.Aspect

> 编译期切面层：Roslyn 增量源码生成器，按特性生成参数校验、分布式缓存、分布式锁、声明式 HTTP 调用等代理实现，产物位于 analyzers/dotnet/cs。

> 公开类型 **29** 个 · 公开成员 **48** 个 · 类文档 **27** 个 · 源码 `src/Snail.Aspect/`

> 目录结构镜像源码：每个含公开类型的 `.cs` 对应一个同名 `.md`，文件内直接平铺类型与成员说明。返回总索引：[Snail.NET 源码 API 文档](../README.html)

## 源码目录结构

测试page同步Actions

- Common/
  - Attributes/
    - [AspectAttribute.md](Common/Attributes/AspectAttribute.html) — 1 个类型 / 0 个成员
    - [AspectDisabledAttribute.md](Common/Attributes/AspectDisabledAttribute.html) — 1 个类型 / 0 个成员
- Distribution/
  - Attributes/
    - [CacheAspectAttribute.md](Distribution/Attributes/CacheAspectAttribute.html) — 1 个类型 / 4 个成员
    - [CacheKeyAttribute.md](Distribution/Attributes/CacheKeyAttribute.html) — 1 个类型 / 0 个成员
    - [CacheMethodAttribute.md](Distribution/Attributes/CacheMethodAttribute.html) — 3 个类型 / 5 个成员
    - [ExpireAttribute.md](Distribution/Attributes/ExpireAttribute.html) — 1 个类型 / 1 个成员
    - [LockAspectAttribute.md](Distribution/Attributes/LockAspectAttribute.html) — 1 个类型 / 4 个成员
    - [LockMethodAttribute.md](Distribution/Attributes/LockMethodAttribute.html) — 1 个类型 / 3 个成员
  - Enumerations/
    - [CacheActionType.md](Distribution/Enumerations/CacheActionType.html) — 1 个类型 / 4 个成员
    - [CacheType.md](Distribution/Enumerations/CacheType.html) — 1 个类型 / 2 个成员
  - Interfaces/
    - [ICacheAnalyzer.md](Distribution/Interfaces/ICacheAnalyzer.html) — 1 个类型 / 0 个成员
    - [ILockAnalyzer.md](Distribution/Interfaces/ILockAnalyzer.html) — 1 个类型 / 0 个成员
  - Utils/
    - [CacheAspectHelper.md](Distribution/Utils/CacheAspectHelper.html) — 1 个类型 / 6 个成员
- General/
  - Attributes/
    - [MethodAspectAttribute.md](General/Attributes/MethodAspectAttribute.html) — 1 个类型 / 1 个成员
    - [RequiredAttribute.md](General/Attributes/RequiredAttribute.html) — 1 个类型 / 1 个成员
    - [ValidateAspectAttribute.md](General/Attributes/ValidateAspectAttribute.html) — 1 个类型 / 0 个成员
    - [ValidateDisabledAttribute.md](General/Attributes/ValidateDisabledAttribute.html) — 1 个类型 / 0 个成员
  - Components/
    - [MethodRunContext.md](General/Components/MethodRunContext.html) — 1 个类型 / 4 个成员
  - Extensions/
    - [MethodRunHandleExtensions.md](General/Extensions/MethodRunHandleExtensions.html) — 1 个类型 / 2 个成员
  - Interfaces/
    - [IMethodInterceptor.md](General/Interfaces/IMethodInterceptor.html) — 1 个类型 / 0 个成员
- Web/
  - Attributes/
    - [HttpAspectAttribute.md](Web/Attributes/HttpAspectAttribute.html) — 1 个类型 / 5 个成员
    - [HttpBodyAttribute.md](Web/Attributes/HttpBodyAttribute.html) — 1 个类型 / 0 个成员
    - [HttpMethodAttribute.md](Web/Attributes/HttpMethodAttribute.html) — 1 个类型 / 2 个成员
  - Enumerations/
    - [HttpMethodType.md](Web/Enumerations/HttpMethodType.html) — 1 个类型 / 2 个成员
  - Interfaces/
    - [IHttpAnalyzer.md](Web/Interfaces/IHttpAnalyzer.html) — 1 个类型 / 0 个成员
  - Utils/
    - [HttpAspectHelper.md](Web/Utils/HttpAspectHelper.html) — 1 个类型 / 1 个成员
- [SourceGenerator.md](SourceGenerator.html) — 1 个类型 / 1 个成员
