---
layout: default
title: HttpOptions
parent: "Web / DataModels"
ancestor: Snail.Abstractions
nav_order: 1
---

> 源码 `src/Snail.Abstractions/Web/DataModels/HttpOptions.cs` · 1 个公开类型 / 3 个公开成员 · [返回包目录](../../README.html)

---

## 类 `HttpOptions`

> 命名空间 `Snail.Abstractions.Web.DataModels` · 定义于第 9 行

```csharp
public class HttpOptions : IHttpOptions
```

HTTP请求配置选项

做默认实现

### 属性

| 名称 | 签名 | 说明 |
| --- | --- | --- |
| `CompletionOption` | `public HttpCompletionOption? CompletionOption { init; get; }` | 操作在何时视为已完成 1、流式响应时，赋值为：`ResponseHeadersRead` 2、其他情况忽略即可 |
| `Cancellation` | `public CancellationToken? Cancellation { init; get; }` | 取消令牌：用于判断HTTP请求是否停止了 |

### 方法

#### `Resolve`

```csharp
object? IHttpOptions.Resolve<T>(HttpRequestMessage request)
```

解析配置选项

满足一些特定配置选项扩展逻辑，如干预中间件逻辑等

- 类型参数 `T`：配置选项类型
- `request`：http请求对象

**返回**：解析出来的配置选项，不存在则返回null

---
