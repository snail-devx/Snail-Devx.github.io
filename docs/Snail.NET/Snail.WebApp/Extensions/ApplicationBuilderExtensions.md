---
layout: default
title: ApplicationBuilderExtensions
parent: Extensions
ancestor: Snail.WebApp
nav_order: 1
---

> 源码 `src/Snail.WebApp/Extensions/ApplicationBuilderExtensions.cs` · 1 个公开类型 / 2 个公开成员 · [返回包目录](../README.html)

---

## 类 `ApplicationBuilderExtensions`

> 命名空间 `Snail.WebApp.Extensions` · 定义于第 6 行

```csharp
public static class ApplicationBuilderExtensions
```

`IApplicationBuilder`扩展方法

### 方法

#### `UseUrlCors`

```csharp
public static IApplicationBuilder UseUrlCors(this IApplicationBuilder builder)
```

允许跨域URL请求
1、为了和net自带UseCors方法区分，这里命名为“UseUrlCors”
2、api的response.header中增加跨域规则

- `builder`

#### `UseRereadRequestBody`

```csharp
public static IApplicationBuilder UseRereadRequestBody(this IApplicationBuilder builder)
```

启用 请求提交数据 重复读取功能

1、解决actionfilter取不到request.Body数据的问题

- `builder`

---
