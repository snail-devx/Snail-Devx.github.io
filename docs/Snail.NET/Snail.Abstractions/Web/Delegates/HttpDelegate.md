---
layout: default
title: HttpDelegate
parent: "Web / Delegates"
ancestor: Snail.Abstractions
nav_order: 1
---

> 源码 `src/Snail.Abstractions/Web/Delegates/HttpDelegate.cs` · 1 个公开类型 / 0 个公开成员 · [返回包目录](../../README.html)

---

## 委托 `HttpDelegate`

> 命名空间 `Snail.Abstractions.Web.Delegates` · 定义于第 12 行

```csharp
public delegate Task<HttpResponseMessage> HttpDelegate(HttpRequestMessage request, IServerOptions server, IHttpOptions? options)
```

HTTP请求委托

- `request`：请求对象
- `server`：请求服务器地址配置
- `options`：请求发送配置选项

---
