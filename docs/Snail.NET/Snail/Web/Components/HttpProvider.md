---
layout: default
title: HttpProvider
parent: "Web / Components"
ancestor: Snail
nav_order: 3
---

> 源码 `src/Snail/Web/Components/HttpProvider.cs` · 1 个公开类型 / 2 个公开成员 · [返回包目录](../../README.html)

---

## 类 `HttpProvider`

> 命名空间 `Snail.Web.Components` · 定义于第 11 行

```csharp
public sealed class HttpProvider : IHttpProvider
```

HTTP请求提供程序；负责进行实际HTTP请求发送

### 构造方法

| 名称 | 签名 | 说明 |
| --- | --- | --- |
| `HttpProvider` | `public HttpProvider(IHttpManager manager)` | 构造方法 |

**`HttpProvider` 补充说明**

- `manager`：HTTP管理器

### 方法

#### `Send`

```csharp
Task<HttpResponseMessage> IHttpProvider.Send(HttpRequestMessage request, IServerOptions server, IHttpOptions? options)
```

发送HTTP请求

- `request`：请求对象
- `server`：服务器配置选项
- `options`：请求发送配置选项

---
