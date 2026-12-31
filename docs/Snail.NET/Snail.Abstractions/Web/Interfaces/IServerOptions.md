---
layout: default
title: IServerOptions
parent: "Web / Interfaces"
ancestor: Snail.Abstractions
nav_order: 4
---

> 源码 `src/Snail.Abstractions/Web/Interfaces/IServerOptions.cs` · 1 个公开类型 / 3 个公开成员 · [返回包目录](../../README.html)

---

## 接口 `IServerOptions`

> 命名空间 `Snail.Abstractions.Web.Interfaces` · 定义于第 6 行

```csharp
public interface IServerOptions
```

接口约束：服务器配置选项

### 属性

| 名称 | 签名 | 说明 |
| --- | --- | --- |
| `Workspace` | `public string? Workspace { get; }` | 服务器所在工作空间Key值 1、为null根据实际需要走默认值或者报错 |
| `Type` | `public string? Type { get; }` | 服务器类型；用于对多个服务器做分组用 1、无分组的服务器取null即可 2、如http请求服务器，可分为http、https、sdk等分组，做不同用途使用 |
| `Code` | `public string Code { get; }` | 服务器编码 |

---
