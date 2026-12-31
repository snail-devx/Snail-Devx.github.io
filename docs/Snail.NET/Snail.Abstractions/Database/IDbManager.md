---
layout: default
title: IDbManager
parent: Database
ancestor: Snail.Abstractions
nav_order: 6
---

> 源码 `src/Snail.Abstractions/Database/IDbManager.cs` · 1 个公开类型 / 0 个公开成员 · [返回包目录](../README.html)

---

## 接口 `IDbManager`

> 命名空间 `Snail.Abstractions.Database` · 定义于第 11 行

```csharp
public interface IDbManager
```

接口约束：数据库管理器

1、管理数据库服务器地址

2、规划数据中间件逻辑，支持做干涉，如api拦截基于主键id的数据请求，然后走缓存

---
