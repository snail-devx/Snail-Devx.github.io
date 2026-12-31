---
layout: default
title: RunContextMiddleware
parent: Components
ancestor: Snail.WebApp
nav_order: 3
---

> 源码 `src/Snail.WebApp/Components/RunContextMiddleware.cs` · 1 个公开类型 / 2 个公开成员 · [返回包目录](../README.html)

---

## 类 `RunContextMiddleware`

> 命名空间 `Snail.WebApp.Components` · 定义于第 8 行

```csharp
public class RunContextMiddleware : IMiddleware
```

上下文中间件

1、为每个请求构建全新的运行时上下文，互不干扰

### 方法

#### `InvokeAsync`

```csharp
Task IMiddleware.InvokeAsync(HttpContext context, RequestDelegate next)
```

Request handling method.

- `context`：The `HttpContext` for the current request.
- `next`：The delegate representing the remaining middleware in the request pipeline.

**返回**：A `Task` that represents the execution of this middleware.

#### `Initialize`

```csharp
protected virtual void Initialize(in RunContext context, in HttpContext http)
```

请求初始化【运行时上下文】

- `http`：HTTP请求对象
- `context`：全新的运行时上下文

---
