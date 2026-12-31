---
layout: default
title: IBootstrapper
parent: "Common / Interfaces"
ancestor: Snail.Abstractions
nav_order: 1
---

> 源码 `src/Snail.Abstractions/Common/Interfaces/IBootstrapper.cs` · 1 个公开类型 / 0 个公开成员 · [返回包目录](../../README.html)

---

## 接口 `IBootstrapper`

> 命名空间 `Snail.Abstractions.Common.Interfaces` · 定义于第 9 行

```csharp
public interface IBootstrapper
```

接口约束：应用引导程序

1、应用启动时，自动加载所有实现此接口的组件，进行应用程序初始化

2、初步需求场景：在使用mongo数据库时，需要在程序启动时，自动注入一些自定义序列化器，用于进行接口、抽象类的数据推断

3、需要`IApplication`实现类集成作为内置功能

---
