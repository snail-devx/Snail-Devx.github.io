---
layout: default
title: CookieMiddleware
parent: Components
ancestor: Snail.WebApp
nav_order: 2
---

> 源码 `src/Snail.WebApp/Components/CookieMiddleware.cs` · 1 个公开类型 / 1 个公开成员 · [返回包目录](../README.html)

---

## 类 `CookieMiddleware`

> 命名空间 `Snail.WebApp.Components` · 定义于第 13 行

```csharp
public sealed class CookieMiddleware : IMiddleware
```

Cookie中间件

1、解决外部传入cookie值包含“{”、“}”等关键字时，无法识别的问题

2、确保此中间件在第一位执行，否则可能导致前面取到的cookie有问题

### 方法

#### `InvokeAsync`

```csharp
Task IMiddleware.InvokeAsync(HttpContext context, RequestDelegate next)
```

Request handling method.

- `context`：The `HttpContext` for the current request.
- `next`：The delegate representing the remaining middleware in the request pipeline.

**返回**：A `Task` that represents the execution of this middleware.

---
