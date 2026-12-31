---
layout: default
title: IDbRouting
parent: "Database / Interfaces"
ancestor: Snail.Abstractions
nav_order: 7
---

> 源码 `src/Snail.Abstractions/Database/Interfaces/IDbRouting.cs` · 1 个公开类型 / 0 个公开成员 · [返回包目录](../../README.html)

---

## 接口 `IDbRouting`

> 命名空间 `Snail.Abstractions.Database.Interfaces` · 定义于第 8 行

```csharp
public interface IDbRouting
```

数据库路由接口
1、实现实体保存/插入时分片存储；直接在数据库实体上实现即可
2、具体能否实现分片存储，还得看数据库和具体`IDbProvider`实现类是否是否支持

---
