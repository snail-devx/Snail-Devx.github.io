---
layout: default
title: IServerManager
parent: Web
ancestor: Snail.Abstractions
nav_order: 8
---

> 源码 `src/Snail.Abstractions/Web/IServerManager.cs` · 1 个公开类型 / 0 个公开成员 · [返回包目录](../README.html)

---

## 接口 `IServerManager`

> 命名空间 `Snail.Abstractions.Web` · 定义于第 11 行

```csharp
public interface IServerManager
```

接口约束：服务器管理器

1、支撑http、rabbitmq、redis等可抽取成workspace-section-code模式管理服务器地址的模块

2、配合各个管理器使用，实现实例不基于【依赖注入】做处理

---
