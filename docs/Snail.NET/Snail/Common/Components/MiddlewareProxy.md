---
layout: default
title: MiddlewareProxy
parent: "Common / Components"
ancestor: Snail
nav_order: 3
---

> 源码 `src/Snail/Common/Components/MiddlewareProxy.cs` · 1 个公开类型 / 3 个公开成员 · [返回包目录](../../README.html)

---

## 类 `MiddlewareProxy`

> 命名空间 `Snail.Common.Components` · 定义于第 12 行

```csharp
public class MiddlewareProxy<Middleware> : IMiddlewareProxy<Middleware> where Middleware : Delegate
```

中间件代理器

1、实现洋葱模型，管道式编程

2、支持Name命名，用于固化顺序使用

- 类型参数 `Middleware`：中间件委托对象

### 构造方法

| 名称 | 签名 | 说明 |
| --- | --- | --- |
| `MiddlewareProxy` | `public MiddlewareProxy()` | 默认无参构造方法 |

### 方法

#### `Use`

```csharp
IMiddlewareProxy<Middleware> IMiddlewareProxy<Middleware>.Use(in string? name, in Func<Middleware, Middleware>? middleware)
```

使用中间件

- `name`：中间件名称；传入确切值，则会先查找同名中间件是否存在，若存在则替换到原先为止；否则始终追加
- `middleware`：中间件委托；为null表示占位，此时`name`不能为null

**返回**：代理器自身，方便立案时调用

#### `Build`

```csharp
Middleware IMiddlewareProxy<Middleware>.Build(in Middleware start, in bool onionMode)
```

构建中间件执行委托

- `start`：入口委托；所有中间件都执行了，再执行此委托处理实际业务逻辑
- `onionMode`：洋葱模式，越早use的中间件越早执行；否则越晚use的中间件越早执行

**返回**：中间件执行委托

---
