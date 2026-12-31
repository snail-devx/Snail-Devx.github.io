---
layout: default
title: ServerAttribute
parent: "Web / Attributes"
ancestor: Snail.Abstractions
nav_order: 3
---

> 源码 `src/Snail.Abstractions/Web/Attributes/ServerAttribute.cs` · 1 个公开类型 / 4 个公开成员 · [返回包目录](../../README.html)

---

## 类 `ServerAttribute`

> 命名空间 `Snail.Abstractions.Web.Attributes` · 定义于第 11 行

```csharp
public class ServerAttribute : Attribute, IParameter<IServerOptions>
```

特性标签：【依赖注入】构建实例时的构造方法中`IServerOptions`类型参数值

### 属性

| 名称 | 签名 | 说明 |
| --- | --- | --- |
| `Workspace` | `public string? Workspace { init; get; }` | 服务器所在工作空间Key值 1、为null根据实际需要走默认值或者报错 |
| `Type` | `public string? Type { init; get; }` | 服务器类型；用于对多个服务器做分组用 1、无分组的服务器取null即可 2、如http请求服务器，可分为http、https、sdk等分组，做不同用途使用 |
| `Code` | `public required string Code { init; get; }` | 服务器编码 |

### 方法

#### `GetParameter`

```csharp
IServerOptions? IParameter<IServerOptions>.GetParameter(in IDIManager manager)
```

获取参数值；由外部自己构建

- `manager`：DI管理器实例

---
