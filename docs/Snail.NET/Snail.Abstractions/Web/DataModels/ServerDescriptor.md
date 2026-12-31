---
layout: default
title: ServerDescriptor
parent: "Web / DataModels"
ancestor: Snail.Abstractions
nav_order: 3
---

> 源码 `src/Snail.Abstractions/Web/DataModels/ServerDescriptor.cs` · 1 个公开类型 / 4 个公开成员 · [返回包目录](../../README.html)

---

## 类 `ServerDescriptor`

> 命名空间 `Snail.Abstractions.Web.DataModels` · 定义于第 8 行

```csharp
public sealed class ServerDescriptor : ServerOptions, IServerOptions
```

服务器描述器

### 构造方法

| 名称 | 签名 | 说明 |
| --- | --- | --- |
| `ServerDescriptor` | `public ServerDescriptor(string code, string server) : this(workspace: null, type: null, code, server)` | 构造方法：`Workspace`、`Type`强制为null |
| `ServerDescriptor` | `public ServerDescriptor(string? workspace, string code, string server) : this(workspace, type: null, code, server)` | 构造方法；`Type`强制为null |
| `ServerDescriptor` | `public ServerDescriptor(string? workspace, string? type, string code, string server) : base(workspace, type, code)` | 构造方法 |

**`ServerDescriptor` 补充说明**

- `code`：服务器编码
- `server`：服务器地址

**`ServerDescriptor` 补充说明**

- `workspace`：服务器所在工作空间Key值
- `code`：服务器编码
- `server`：服务器地址

**`ServerDescriptor` 补充说明**

- `workspace`：服务器所在工作空间Key值
- `type`：服务器节配置，如http、https、sdk、grpc等标记区分
- `code`：服务器编码
- `server`：服务器地址

### 属性

| 名称 | 签名 | 说明 |
| --- | --- | --- |
| `Server` | `public string Server { private init; get; }` | 服务器地址 |

---
