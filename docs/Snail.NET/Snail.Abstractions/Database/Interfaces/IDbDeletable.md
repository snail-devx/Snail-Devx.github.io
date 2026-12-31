---
layout: default
title: IDbDeletable
parent: "Database / Interfaces"
ancestor: Snail.Abstractions
nav_order: 2
---

> 源码 `src/Snail.Abstractions/Database/Interfaces/IDbDeletable.cs` · 1 个公开类型 / 0 个公开成员 · [返回包目录](../../README.html)

---

## 接口 `IDbDeletable`

> 命名空间 `Snail.Abstractions.Database.Interfaces` · 定义于第 10 行

```csharp
public interface IDbDeletable<DbModel> where DbModel : class
```

数据库删除接口

- 类型参数 `DbModel`：数据库实体；需被`DbTableAttribute`特性标记

---
