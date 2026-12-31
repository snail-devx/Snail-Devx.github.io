---
layout: default
title: HttpManagerExtensions
parent: "Web / Extensions"
ancestor: Snail.Abstractions
nav_order: 3
---

> 源码 `src/Snail.Abstractions/Web/Extensions/HttpManagerExtensions.cs` · 1 个公开类型 / 5 个公开成员 · [返回包目录](../../README.html)

---

## 类 `HttpManagerExtensions`

> 命名空间 `Snail.Abstractions.Web.Extensions` · 定义于第 9 行

```csharp
public static class HttpManagerExtensions
```

`IHttpManager`扩展方法

### 方法

#### `Use`

```csharp
public IHttpManager Use(IHttpMiddleware middleware)
```

使用中间件：name为null

- `middleware`：中间件

#### `Use`

```csharp
public IHttpManager Use(string? name, IHttpMiddleware middleware)
```

使用中间件

- `name`：中间件名称
- `middleware`：中间件

#### `Use`

```csharp
public IHttpManager Use(Action<HttpRequestMessage, IServerOptions> middleware)
```

使用中间件：name为null

- `middleware`：中间件

#### `Use`

```csharp
public IHttpManager Use(string? name, Action<HttpRequestMessage, IServerOptions> middleware)
```

使用中间件

- `name`：中间件名称
- `middleware`：中间件

#### `Use`

```csharp
public IHttpManager Use(Func<HttpDelegate, HttpDelegate> middleware)
```

使用中间件：name为null

- `middleware`：中间件

---
