---
layout: default
title: TelemetryMiddleware
parent: Components
ancestor: Snail.WebApp
nav_order: 6
---

> 源码 `src/Snail.WebApp/Components/TelemetryMiddleware.cs` · 1 个公开类型 / 2 个公开成员 · [返回包目录](../README.html)

---

## 类 `TelemetryMiddleware`

> 命名空间 `Snail.WebApp.Components` · 定义于第 8 行

```csharp
public class TelemetryMiddleware : IMiddleware
```

遥测中间件

1、读取http的header、cookie等信息，分析出标准化的遥测数据

2、这里不做日志写入，在`ActionBaseFilter`组件中进行日志详细写入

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

- `http`
- `context`

---
