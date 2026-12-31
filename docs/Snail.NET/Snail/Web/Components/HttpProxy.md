---
layout: default
title: HttpProxy
parent: "Web / Components"
ancestor: Snail
nav_order: 4
---

> 源码 `src/Snail/Web/Components/HttpProxy.cs` · 1 个公开类型 / 3 个公开成员 · [返回包目录](../../README.html)

---

## 类 `HttpProxy`

> 命名空间 `Snail.Web.Components` · 定义于第 11 行

```csharp
public sealed class HttpProxy : PoolableObject<HttpClient>, IPoolable
```

HTTP 代理类

1、代理`HttpClient`实现hc复用

2、自动管理回收空闲hc

### 方法

#### `Using`

```csharp
IPoolable IPoolable.Using()
```

使用对象

#### `Used`

```csharp
void IPoolable.Used()
```

对象使用完了

#### `Send`

```csharp
public static Task<HttpResponseMessage> Send(Uri baseAddress, in HttpRequestMessage request, in IHttpOptions? options = null)
```

发送HTTP请求

- `baseAddress`：请求服务器地址
- `request`：请求对象
- `options`：请求发送配置选项

---
