---
layout: default
title: HttpRequestorExtensions
parent: "Web / Extensions"
ancestor: Snail.Abstractions
nav_order: 4
---

> 源码 `src/Snail.Abstractions/Web/Extensions/HttpRequestorExtensions.cs` · 1 个公开类型 / 4 个公开成员 · [返回包目录](../../README.html)

---

## 类 `HttpRequestorExtensions`

> 命名空间 `Snail.Abstractions.Web.Extensions` · 定义于第 11 行

```csharp
public static class HttpRequestorExtensions
```

`IHttpRequestor`扩展方法

### 方法

#### `Get`

```csharp
public static Task<HttpResult> Get(this IHttpRequestor requestor, string url, IHttpOptions? options = null)
```

发送Get请求

**说明 / 注意事项**

暂时不支持delete请求提交数据

- `requestor`：HTTP请求器
- `url`：请求url地址
- `options`：http请求配置选项

#### `Post`

```csharp
public static Task<HttpResult> Post<T>(this IHttpRequestor requestor, string url, T? data = default, IHttpOptions? options = null)
```

发送Post请求

- 类型参数 `T`：提交数据的类型
- `requestor`：HTTP请求器
- `url`：请求url地址
- `data`：提交数据
- `options`：http请求配置选项

#### `Put`

```csharp
public static Task<HttpResult> Put<T>(this IHttpRequestor requestor, string url, T? data = default, IHttpOptions? options = null)
```

发送Put请求

- 类型参数 `T`：提交数据的类型
- `requestor`：HTTP请求器
- `url`：请求url地址
- `data`：提交数据
- `options`：http请求配置选项

#### `Delete`

```csharp
public static Task<HttpResult> Delete(this IHttpRequestor requestor, string url, IHttpOptions? options = null)
```

发送Delete请求

**说明 / 注意事项**

暂时不支持delete请求提交数据

- `requestor`：HTTP请求器
- `url`：请求url地址
- `options`：http请求配置选项

---
