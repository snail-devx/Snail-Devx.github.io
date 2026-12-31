---
layout: default
title: RunContextMiddleware
parent: "Web / Components"
ancestor: Snail
nav_order: 5
---

> 源码 `src/Snail/Web/Components/RunContextMiddleware.cs` · 1 个公开类型 / 2 个公开成员 · [返回包目录](../../README.html)

---

## 类 `RunContextMiddleware`

> 命名空间 `Snail.Web.Components` · 定义于第 10 行

```csharp
public class RunContextMiddleware : IHttpMiddleware
```

【运行时上下文】中间件

### 方法

#### `Send`

```csharp
Task<HttpResponseMessage> IHttpMiddleware.Send(HttpRequestMessage request, IServerOptions server, IHttpOptions? options, HttpDelegate next)
```

发送请求

- `request`：http请求
- `server`：请求服务器
- `options`：请求发送配置选项
- `next`：下一个操作

#### `Initialize`

```csharp
protected virtual void Initialize(HttpRequestMessage request, RunContext context, IHttpOptions? options)
```

基于【运行时上下文】初始化HTTP请求

- `request`：HTTP请求消息
- `context`：当前运行时上下文
- `options`：请求发送配置选项

---
