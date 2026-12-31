---
layout: default
title: LifeTimeType
parent: "Dependency / Enumerations"
ancestor: Snail.Abstractions
nav_order: 1
---

> 源码 `src/Snail.Abstractions/Dependency/Enumerations/LifeTimeType.cs` · 1 个公开类型 / 3 个公开成员 · [返回包目录](../../README.html)

---

## 枚举 `LifetimeType`

> 命名空间 `Snail.Abstractions.Dependency.Enumerations` · 定义于第 6 行

```csharp
public enum LifetimeType
```

生命周期类型

### 枚举值

| 名称 | 签名 | 说明 |
| --- | --- | --- |
| `Singleton` | `Singleton = 0` | 单例模式 1、全局只有一个对象 2、如`IApplication`实例下全局只有一个对象；不同`IApplication`实例下隔离 |
| `Scope` | `Scope = 10` | 容器单例模式 1、每个`IDIManager`下只有一个对象 2、如ASP.NET Core的每个HTTP请求就会构建一个全新的`IDIManager` |
| `Transient` | `Transient = 20` | 瞬时模式 1、每次全新构建 |

---
