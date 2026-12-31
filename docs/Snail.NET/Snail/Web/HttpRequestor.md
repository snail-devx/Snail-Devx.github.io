---
layout: default
title: HttpRequestor
parent: Web
ancestor: Snail
nav_order: 4
---

> 源码 `src/Snail/Web/HttpRequestor.cs` · 1 个公开类型 / 2 个公开成员 · [返回包目录](../README.html)

---

## 类 `HttpRequestor`

> 命名空间 `Snail.Web` · 定义于第 13 行

```csharp
public sealed class HttpRequestor : IHttpRequestor
```

HTTP请求器；负责发送HTTP请求到具体的`IHttpProvider`

### 构造方法

| 名称 | 签名 | 说明 |
| --- | --- | --- |
| `HttpRequestor` | `public HttpRequestor(IDIManager di, IServerOptions server, IHttpProvider? provider = null)` | 构造方法 |

**`HttpRequestor` 补充说明**

- `di`
- `server`：服务器配置选项；非null，请求发往哪台服务器
- `provider`：HTTP提供程序；为null则使用默认的

### 方法

#### `Send`

```csharp
async Task<HttpResult> IHttpRequestor.Send(HttpRequestMessage request, IHttpOptions? options)
```

发送请求；异步可等待

- `request`：请求对象
- `options`：请求发送配置选项

**返回**：返回结果

---
