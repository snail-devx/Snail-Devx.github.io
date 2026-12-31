---
layout: default
title: Snail
parent: Snail.NET
nav_order: 2
has_toc: false
---

# Snail

> 核心实现与运行时基座：应用启动流程、程序集扫描、自带 DI 容器、App_Setting XML 配置加载、日志门面与各类管理器默认实现，不绑定具体数据库或中间件。

> 公开类型 **51** 个 · 公开成员 **275** 个 · 类文档 **50** 个 · 源码 `src/Snail/`

> 目录结构镜像源码：每个含公开类型的 `.cs` 对应一个同名 `.md`，文件内直接平铺类型与成员说明。返回总索引：[Snail.NET 源码 API 文档](../README.html)

## 源码目录结构

- Common/
  - Components/
    - [JsonBootstrapper.md](Common/Components/JsonBootstrapper.html) — 1 个类型 / 3 个成员
    - [LowercaseContractResolver.md](Common/Components/LowercaseContractResolver.html) — 1 个类型 / 1 个成员
    - [MiddlewareProxy.md](Common/Components/MiddlewareProxy.html) — 1 个类型 / 3 个成员
    - [ParameterAnalyzer.md](Common/Components/ParameterAnalyzer.html) — 1 个类型 / 5 个成员
- Database/
  - Components/
    - [DbCacheAnalyzer.md](Database/Components/DbCacheAnalyzer.html) — 1 个类型 / 4 个成员
    - [DbDeletable.md](Database/Components/DbDeletable.html) — 1 个类型 / 5 个成员
    - [DbFilterFormatter.md](Database/Components/DbFilterFormatter.html) — 1 个类型 / 38 个成员
    - [DbModelJsonResolver.md](Database/Components/DbModelJsonResolver.html) — 1 个类型 / 2 个成员
    - [DbModelProxy.md](Database/Components/DbModelProxy.html) — 1 个类型 / 16 个成员
    - [DbProvider.md](Database/Components/DbProvider.html) — 1 个类型 / 3 个成员
    - [DbProviderCacheProxy.md](Database/Components/DbProviderCacheProxy.html) — 1 个类型 / 14 个成员
    - [DbQueryable.md](Database/Components/DbQueryable.html) — 1 个类型 / 23 个成员
    - [DbUpdatable.md](Database/Components/DbUpdatable.html) — 1 个类型 / 8 个成员
  - Utils/
    - [DbFilterHelper.md](Database/Utils/DbFilterHelper.html) — 1 个类型 / 4 个成员
  - [DbManager.md](Database/DbManager.html) — 1 个类型 / 4 个成员
- Dependency/
  - Components/
    - [TypeProxy.md](Dependency/Components/TypeProxy.html) — 1 个类型 / 7 个成员
  - Utils/
    - [DIHelper.md](Dependency/Utils/DIHelper.html) — 1 个类型 / 1 个成员
  - [DIManager.md](Dependency/DIManager.html) — 1 个类型 / 10 个成员
- Distribution/
  - Components/
    - [CacheAnalyzer.md](Distribution/Components/CacheAnalyzer.html) — 1 个类型 / 2 个成员
    - [LockAnalyzer.md](Distribution/Components/LockAnalyzer.html) — 1 个类型 / 1 个成员
  - [Cacher.md](Distribution/Cacher.html) — 1 个类型 / 26 个成员
  - [Locker.md](Distribution/Locker.html) — 1 个类型 / 3 个成员
- ErrorCode/
  - [ErrorCodeManager.md](ErrorCode/ErrorCodeManager.html) — 1 个类型 / 3 个成员
- Identity/
  - Components/
    - [GuidIdProvider.md](Identity/Components/GuidIdProvider.html) — 1 个类型 / 1 个成员
    - [SnowFlakeIdProvider.md](Identity/Components/SnowFlakeIdProvider.html) — 1 个类型 / 2 个成员
    - [SnowFlakeIdWorker.md](Identity/Components/SnowFlakeIdWorker.html) — 1 个类型 / 3 个成员
  - [IdGenerator.md](Identity/IdGenerator.html) — 1 个类型 / 2 个成员
- Logging/
  - [Logger.md](Logging/Logger.html) — 1 个类型 / 4 个成员
- Message/
  - Components/
    - [MessageInitializer.md](Message/Components/MessageInitializer.html) — 1 个类型 / 3 个成员
    - [MessageSerializer.md](Message/Components/MessageSerializer.html) — 1 个类型 / 2 个成员
    - [RunContextMiddleware.md](Message/Components/RunContextMiddleware.html) — 1 个类型 / 4 个成员
    - [TelemetryMiddleware.md](Message/Components/TelemetryMiddleware.html) — 1 个类型 / 6 个成员
  - DataModels/
    - [MessageLogDescriptor.md](Message/DataModels/MessageLogDescriptor.html) — 2 个类型 / 4 个成员
  - [MessageManager.md](Message/MessageManager.html) — 1 个类型 / 5 个成员
  - [Messenger.md](Message/Messenger.html) — 1 个类型 / 3 个成员
- Setting/
  - [SettingFactory.md](Setting/SettingFactory.html) — 1 个类型 / 2 个成员
  - [SettingManager.md](Setting/SettingManager.html) — 1 个类型 / 4 个成员
- Validation/
  - [Validator.md](Validation/Validator.html) — 1 个类型 / 0 个成员
- Web/
  - Components/
    - [HttpAnalyzer.md](Web/Components/HttpAnalyzer.html) — 1 个类型 / 1 个成员
    - [HttpInitializer.md](Web/Components/HttpInitializer.html) — 1 个类型 / 3 个成员
    - [HttpProvider.md](Web/Components/HttpProvider.html) — 1 个类型 / 2 个成员
    - [HttpProxy.md](Web/Components/HttpProxy.html) — 1 个类型 / 3 个成员
    - [RunContextMiddleware.md](Web/Components/RunContextMiddleware.html) — 1 个类型 / 2 个成员
    - [TelemetryMiddleware.md](Web/Components/TelemetryMiddleware.html) — 1 个类型 / 4 个成员
  - DataModels/
    - [ResponseLogDescriptor.md](Web/DataModels/ResponseLogDescriptor.html) — 1 个类型 / 3 个成员
    - [SendLogDescriptor.md](Web/DataModels/SendLogDescriptor.html) — 1 个类型 / 4 个成员
  - [HttpManager.md](Web/HttpManager.html) — 1 个类型 / 3 个成员
  - [HttpRequestor.md](Web/HttpRequestor.html) — 1 个类型 / 2 个成员
  - [ServerManager.md](Web/ServerManager.html) — 1 个类型 / 3 个成员
- [Application.md](Application.html) — 1 个类型 / 14 个成员
