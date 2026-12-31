---
layout: default
title: IHttpManager
parent: Web
ancestor: Snail.Abstractions
nav_order: 6
---

> 源码 `src/Snail.Abstractions/Web/IHttpManager.cs` · 1 个公开类型 / 0 个公开成员 · [返回包目录](../README.html)

---

## 接口 `IHttpManager`

> 命名空间 `Snail.Abstractions.Web` · 定义于第 11 行

```csharp
public interface IHttpManager : IServerManager, IMiddlewareProxy<HttpDelegate>
```

接口约束：HTTP管理器，负责管理HTTP服务器、HTTP中间件管理

1、实现`IServerManager`进行服务器管理

2、实现`IMiddlewareProxy{HttpDelegate}`实现中间件管理；支持中间件干涉http请求发送

---
