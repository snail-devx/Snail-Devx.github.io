---
layout: default
title: Snail.Utilities
parent: Snail.NET
nav_order: 13
has_toc: false
---

# Snail.Utilities

> 基础工具库：常用类型扩展、并发安全集合、对象池、运行时上下文、统一结果封装及 IO / XML / 序列化 / 线程异步助手，与 Snail 框架无强耦合。

> 公开类型 **59** 个 · 公开成员 **367** 个 · 类文档 **56** 个 · 源码 `src/Snail.Utilities/`

> 目录结构镜像源码：每个含公开类型的 `.cs` 对应一个同名 `.md`，文件内直接平铺类型与成员说明。返回总索引：[Snail.NET 源码 API 文档](../README.html)

## 源码目录结构

- Collections/
  - Extensions/
    - [DictionaryExtensions.md](Collections/Extensions/DictionaryExtensions.html) — 1 个类型 / 6 个成员
    - [EnumerableExtensions.md](Collections/Extensions/EnumerableExtensions.html) — 1 个类型 / 7 个成员
    - [ListExtensions.md](Collections/Extensions/ListExtensions.html) — 1 个类型 / 15 个成员
  - Utils/
    - [DictionaryHelper.md](Collections/Utils/DictionaryHelper.html) — 1 个类型 / 4 个成员
    - [EnumerableHelper.md](Collections/Utils/EnumerableHelper.html) — 1 个类型 / 4 个成员
    - [ListHelper.md](Collections/Utils/ListHelper.html) — 1 个类型 / 5 个成员
  - [LockList.md](Collections/LockList.html) — 1 个类型 / 20 个成员
  - [LockMap.md](Collections/LockMap.html) — 1 个类型 / 14 个成员
- Common/
  - Delegates/
    - [MethodDelegate.md](Common/Delegates/MethodDelegate.html) — 1 个类型 / 0 个成员
  - Extensions/
    - [ArrayExtensions.md](Common/Extensions/ArrayExtensions.html) — 1 个类型 / 9 个成员
    - [ByteExtensions.md](Common/Extensions/ByteExtensions.html) — 1 个类型 / 1 个成员
    - [DateTimeExtensions.md](Common/Extensions/DateTimeExtensions.html) — 1 个类型 / 12 个成员
    - [EnumExtensions.md](Common/Extensions/EnumExtensions.html) — 1 个类型 / 4 个成员
    - [ExceptionExtensions.md](Common/Extensions/ExceptionExtensions.html) — 1 个类型 / 1 个成员
    - [IIdentifiableExtensions.md](Common/Extensions/IIdentifiableExtensions.html) — 1 个类型 / 3 个成员
    - [NumberExtensions.md](Common/Extensions/NumberExtensions.html) — 1 个类型 / 4 个成员
    - [ObjectExtensions.md](Common/Extensions/ObjectExtensions.html) — 1 个类型 / 8 个成员
    - [SerializationInfoExtensions.md](Common/Extensions/SerializationInfoExtensions.html) — 1 个类型 / 4 个成员
    - [SpanExtensions.md](Common/Extensions/SpanExtensions.html) — 1 个类型 / 10 个成员
    - [StringExtensions.md](Common/Extensions/StringExtensions.html) — 1 个类型 / 22 个成员
    - [TypeExtensions.md](Common/Extensions/TypeExtensions.html) — 1 个类型 / 9 个成员
    - [ValueTypeExtensions.md](Common/Extensions/ValueTypeExtensions.html) — 1 个类型 / 20 个成员
  - Interfaces/
    - [IIdentifiable.md](Common/Interfaces/IIdentifiable.html) — 1 个类型 / 1 个成员
    - [IPayload.md](Common/Interfaces/IPayload.html) — 1 个类型 / 0 个成员
    - [IPerformance.md](Common/Interfaces/IPerformance.html) — 1 个类型 / 1 个成员
    - [IPoolable.md](Common/Interfaces/IPoolable.html) — 1 个类型 / 0 个成员
    - [IValidatable.md](Common/Interfaces/IValidatable.html) — 1 个类型 / 0 个成员
  - Utils/
    - [ArrayHelper.md](Common/Utils/ArrayHelper.html) — 1 个类型 / 4 个成员
    - [DelegateHelper.md](Common/Utils/DelegateHelper.html) — 1 个类型 / 40 个成员
    - [DiagnosticsHelper.md](Common/Utils/DiagnosticsHelper.html) — 1 个类型 / 2 个成员
    - [ExceptionHelper.md](Common/Utils/ExceptionHelper.html) — 1 个类型 / 8 个成员
    - [ObjectHelper.md](Common/Utils/ObjectHelper.html) — 1 个类型 / 2 个成员
    - [StringHelper.md](Common/Utils/StringHelper.html) — 1 个类型 / 5 个成员
    - [TimerHelper.md](Common/Utils/TimerHelper.html) — 1 个类型 / 2 个成员
    - [TypeHelper.md](Common/Utils/TypeHelper.html) — 1 个类型 / 6 个成员
    - [ValueTypeHelper.md](Common/Utils/ValueTypeHelper.html) — 1 个类型 / 6 个成员
  - [Disposable.md](Common/Disposable.html) — 1 个类型 / 3 个成员
  - [ObjectAsyncPool.md](Common/ObjectAsyncPool.html) — 1 个类型 / 10 个成员
  - [ObjectPool.md](Common/ObjectPool.html) — 1 个类型 / 6 个成员
  - [Payload.md](Common/Payload.html) — 1 个类型 / 0 个成员
  - [PoolableObject.md](Common/PoolableObject.html) — 2 个类型 / 5 个成员
  - [RunContext.md](Common/RunContext.html) — 1 个类型 / 12 个成员
  - [RunResult.md](Common/RunResult.html) — 2 个类型 / 19 个成员
- IO/
  - Utils/
    - [DirectoryHelper.md](IO/Utils/DirectoryHelper.html) — 1 个类型 / 1 个成员
    - [FileHelper.md](IO/Utils/FileHelper.html) — 1 个类型 / 1 个成员
- Linq/
  - Extensions/
    - [ExpressionExtensions.md](Linq/Extensions/ExpressionExtensions.html) — 1 个类型 / 4 个成员
- Threading/
  - Extensions/
    - [AsyncLocalExtensions.md](Threading/Extensions/AsyncLocalExtensions.html) — 1 个类型 / 1 个成员
    - [LockSlimExtension.md](Threading/Extensions/LockSlimExtension.html) — 1 个类型 / 19 个成员
    - [ObjectExtensions.md](Threading/Extensions/ObjectExtensions.html) — 1 个类型 / 6 个成员
    - [SemaphoreSlimExtensions.md](Threading/Extensions/SemaphoreSlimExtensions.html) — 1 个类型 / 1 个成员
    - [TaskExtensions.md](Threading/Extensions/TaskExtensions.html) — 1 个类型 / 2 个成员
  - [AsyncLock.md](Threading/AsyncLock.html) — 2 个类型 / 4 个成员
- Web/
  - Extensions/
    - [HttpHeadersExtensions.md](Web/Extensions/HttpHeadersExtensions.html) — 1 个类型 / 3 个成员
    - [UriExtensions.md](Web/Extensions/UriExtensions.html) — 1 个类型 / 2 个成员
- Xml/
  - Extensions/
    - [XmlExtensions.md](Xml/Extensions/XmlExtensions.html) — 1 个类型 / 8 个成员
  - Utils/
    - [XmlHelper.md](Xml/Utils/XmlHelper.html) — 1 个类型 / 1 个成员
