---
layout: default
title: ServerOptions
parent: "Web / DataModels"
ancestor: Snail.Abstractions
nav_order: 4
---

> 源码 `src/Snail.Abstractions/Web/DataModels/ServerOptions.cs` · 1 个公开类型 / 7 个公开成员 · [返回包目录](../../README.html)

---

## 类 `ServerOptions`

> 命名空间 `Snail.Abstractions.Web.DataModels` · 定义于第 8 行

```csharp
public class ServerOptions : IServerOptions
```

服务器配置选项

### 构造方法

| 名称 | 签名 | 说明 |
| --- | --- | --- |
| `ServerOptions` | `public ServerOptions(string code) : this(workspace: null, type: null, code)` | 构造方法；workspace、type为null |
| `ServerOptions` | `public ServerOptions(string? workspace, string code) : this(workspace, type: null, code)` | 构造方法；type为null |
| `ServerOptions` | `public ServerOptions(string? workspace, string? type, string code)` | 构造方法 |

**`ServerOptions` 补充说明**

- `code`：服务器编码；不可为空

**`ServerOptions` 补充说明**

- `workspace`：工作空间Key值；为空强制null
- `code`：服务器编码；不可为空

**`ServerOptions` 补充说明**

- `workspace`：工作空间Key值；为空强制null
- `type`：服务器组名；为空强制null
- `code`：服务器编码；不可为空

### 属性

| 名称 | 签名 | 说明 |
| --- | --- | --- |
| `Workspace` | `public string? Workspace { private init; get; }` | 服务器所在工作空间Key值 1、为null根据实际需要走默认值或者报错 |
| `Type` | `public string? Type { private init; get; }` | 服务器类型；用于对多个服务器做分组用 1、无分组的服务器取null即可 2、如http请求服务器，可分为http、https、sdk等分组，做不同用途使用 |
| `Code` | `public string Code { private init; get; }` | 服务器编码 |

### 方法

#### `ToString`

```csharp
public override string ToString() => $"Workspace={Workspace ?? "null"} Section={Type ?? "null"} Code={Code ?? "null"}"
```

重写tostring方法

---
