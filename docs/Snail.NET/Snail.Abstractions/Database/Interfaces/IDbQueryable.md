---
layout: default
title: IDbQueryable
parent: "Database / Interfaces"
ancestor: Snail.Abstractions
nav_order: 6
---

> 源码 `src/Snail.Abstractions/Database/Interfaces/IDbQueryable.cs` · 1 个公开类型 / 0 个公开成员 · [返回包目录](../../README.html)

---

## 接口 `IDbQueryable`

> 命名空间 `Snail.Abstractions.Database.Interfaces` · 定义于第 12 行

```csharp
public interface IDbQueryable<DbModel> where DbModel : class
```

数据库查询接口

**说明 / 注意事项**

为了能使用from p in query 模式，这里接口尽可能和`IQueryable`靠拢

- 类型参数 `DbModel`：数据库实体；需被`DbTableAttribute`特性标记

---
