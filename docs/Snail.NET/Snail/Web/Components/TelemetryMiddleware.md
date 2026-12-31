---
layout: default
title: TelemetryMiddleware
parent: "Web / Components"
ancestor: Snail
nav_order: 6
---

> 源码 `src/Snail/Web/Components/TelemetryMiddleware.cs` · 1 个公开类型 / 4 个公开成员 · [返回包目录](../../README.html)

---

## 类 `TelemetryMiddleware`

> 命名空间 `Snail.Web.Components` · 定义于第 21 行

```csharp
public class TelemetryMiddleware : IHttpMiddleware
```

HTTP遥测中间件

1、拦截请求和响应结果，记录相关日志

2、发送请求时，附带标准遥测相关数据

### 属性

| 名称 | 签名 | 说明 |
| --- | --- | --- |
| `Logger` | `protected ILogger Logger { init; get; } = null!` | 日志记录器 |
| `IdGenerator` | `protected IIdGenerator IdGenerator { init; get; } = null!` | 主键Id生成器 |

### 方法

#### `Send`

```csharp
async Task<HttpResponseMessage> IHttpMiddleware.Send(HttpRequestMessage request, IServerOptions server, IHttpOptions? options, HttpDelegate next)
```

发送请求

- `request`：http请求
- `server`：请求服务器
- `options`：请求发送配置选项
- `next`：下一个操作

#### `Initialize`

```csharp
protected virtual void Initialize(in HttpRequestMessage request, RunContext context, IHttpOptions? options, in string parentSpanId, in HttpLogAttribute attr)
```

初始化遥测追踪信息

- `request`：HTTP请求消息
- `context`：当前运行时上下文
- `options`：请求发送配置选项
- `parentSpanId`：父级追踪动作Id
- `attr`：日志记录特性标签

---
