---
layout: default
title: HttpManager
parent: Web
ancestor: Snail
nav_order: 3
---

> 源码 `src/Snail/Web/HttpManager.cs` · 1 个公开类型 / 3 个公开成员 · [返回包目录](../README.html)

---

## 类 `HttpManager`

> 命名空间 `Snail.Web` · 定义于第 16 行

```csharp
public sealed class HttpManager : ServerManager, IHttpManager
```

HTTP管理器，负责管理HTTP服务器、HTTP中间件管理

1、实现`IServerManager`进行服务器管理；读取应用程序配置下直属工作空间的server资源初始化服务器

- 继承`ServerManager`，自动实现`IServerManager`接口所有功能

2、实现`IMiddlewareProxy{HttpDelegate}`实现中间件管理；支持中间件干涉http请求发送

- 内部构建使用`MiddlewareProxy{HttpDelegate}`中转实现

**说明 / 注意事项**

无法多继承，否则可直接

### 构造方法

| 名称 | 签名 | 说明 |
| --- | --- | --- |
| `HttpManager` | `public HttpManager(IApplication app, IDIManager di, IInitializer<IHttpManager>? initializer) : base(app, rsCode: "server")` | 构造方法 |

**`HttpManager` 补充说明**

- `app`
- `di`
- `initializer`

### 方法

#### `Use`

```csharp
IMiddlewareProxy<HttpDelegate> IMiddlewareProxy<HttpDelegate>.Use(in string? name, in Func<HttpDelegate, HttpDelegate>? middleware)
```

使用中间件

- `name`：中间件名称；传入确切值，则会先查找同名中间件是否存在，若存在则替换到原先为止；否则始终追加
- `middleware`：中间件委托；为null表示占位，此时`name`不能为null

**返回**：代理器自身，方便立案时调用

#### `Build`

```csharp
HttpDelegate IMiddlewareProxy<HttpDelegate>.Build(in HttpDelegate start, in bool onionMode)
```

构建中间件执行委托

- `start`：入口委托；所有中间件都执行了，再执行此委托处理实际业务逻辑
- `onionMode`：洋葱模式，越早use的中间件越早执行；否则越晚use的中间件越早执行

**返回**：中间件执行委托

---
