---
layout: default
title: HttpInitializer
parent: "Web / Components"
ancestor: Snail
nav_order: 2
---

> 源码 `src/Snail/Web/Components/HttpInitializer.cs` · 1 个公开类型 / 3 个公开成员 · [返回包目录](../../README.html)

---

## 类 `HttpInitializer`

> 命名空间 `Snail.Web.Components` · 定义于第 12 行

```csharp
public class HttpInitializer : IInitializer<IHttpManager>
```

HTTP初始化器

### 属性

| 名称 | 签名 | 说明 |
| --- | --- | --- |
| `RunContextMiddleware` | `protected IHttpMiddleware RunContextMiddleware { init; get; } = null!` | 上下文插件 |
| `TelemetryMiddleware` | `protected IHttpMiddleware TelemetryMiddleware { init; get; } = null!` | 遥测追踪插件 |

### 方法

#### `Initialize`

```csharp
void IInitializer<IHttpManager>.Initialize(IHttpManager manager)
```

初始化处理

- `manager`

---
