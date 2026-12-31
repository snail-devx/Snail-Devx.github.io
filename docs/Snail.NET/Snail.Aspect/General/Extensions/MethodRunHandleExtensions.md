---
layout: default
title: MethodRunHandleExtensions
parent: "General / Extensions"
ancestor: Snail.Aspect
nav_order: 1
---

> 源码 `src/Snail.Aspect/General/Extensions/MethodRunHandleExtensions.cs` · 1 个公开类型 / 2 个公开成员 · [返回包目录](../../README.html)

---

## 类 `MethodRunHandleExtensions`

> 命名空间 `Snail.Aspect.General.Extensions` · 定义于第 11 行

```csharp
public static class MethodRunHandleExtensions
```

`IMethodInterceptor`扩展方法

### 方法

#### `InterceptAsync`

```csharp
public static async Task<T?> InterceptAsync<T>(this IMethodInterceptor interceptor, Func<Task<T?>> next, MethodRunContext context)
```

拦截异步方法；支持返回返回值

- 类型参数 `T`
- `interceptor`
- `next`
- `context`

#### `Intercept`

```csharp
public static T? Intercept<T>(this IMethodInterceptor interceptor, Func<T?> next, MethodRunContext context)
```

拦截同步方法；支持返回返回值

- 类型参数 `T`
- `interceptor`
- `next`
- `context`

---
