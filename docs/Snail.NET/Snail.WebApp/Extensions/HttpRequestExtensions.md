---
layout: default
title: HttpRequestExtensions
parent: Extensions
ancestor: Snail.WebApp
nav_order: 3
---

> 源码 `src/Snail.WebApp/Extensions/HttpRequestExtensions.cs` · 1 个公开类型 / 4 个公开成员 · [返回包目录](../README.html)

---

## 类 `HttpRequestExtensions`

> 命名空间 `Snail.WebApp.Extensions` · 定义于第 6 行

```csharp
public static class HttpRequestExtensions
```

HttpRequest扩展方法

### 方法

#### `AbsoluteUrl`

```csharp
public static string AbsoluteUrl(this HttpRequest request)
```

获取请求的URL地址，绝对路径，但不包含锚点值

- `request`

#### `UserAgent`

```csharp
public static string? UserAgent(this HttpRequest request)
```

获取请求的 UserAgent 值

- `request`

#### `Referrer`

```csharp
public static string? Referrer(this HttpRequest request)
```

获取请求的 Headers 值

- `request`

#### `ReadStringBody`

```csharp
public async static Task<string> ReadStringBody(this HttpRequest request)
```

读取请求的body值为字符串
1、在api请求过程中，确保body能够被重复读取
2、可通过启用【`UseRereadRequestBody`】中间件完成

- `request`

---
