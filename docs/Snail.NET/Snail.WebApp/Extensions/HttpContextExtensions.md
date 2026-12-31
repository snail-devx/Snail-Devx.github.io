---
layout: default
title: HttpContextExtensions
parent: Extensions
ancestor: Snail.WebApp
nav_order: 2
---

> 源码 `src/Snail.WebApp/Extensions/HttpContextExtensions.cs` · 1 个公开类型 / 2 个公开成员 · [返回包目录](../README.html)

---

## 类 `HttpContextExtensions`

> 命名空间 `Snail.WebApp.Extensions` · 定义于第 6 行

```csharp
public static class HttpContextExtensions
```

HttpContext 扩展

### 方法

#### `SetData`

```csharp
public static void SetData(this HttpContext context, string key, object? value)
```

为当前网络上下文设置数据，方便网络请求操作中共享。

- `context`
- `key`
- `value`

#### `GetData`

```csharp
public static T GetData<T>(this HttpContext context, string key)
```

获取上下文设置的数据

- 类型参数 `T`
- `context`
- `key`

---
