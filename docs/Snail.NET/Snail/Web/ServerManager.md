---
layout: default
title: ServerManager
parent: Web
ancestor: Snail
nav_order: 5
---

> 源码 `src/Snail/Web/ServerManager.cs` · 1 个公开类型 / 3 个公开成员 · [返回包目录](../README.html)

---

## 类 `ServerManager`

> 命名空间 `Snail.Web` · 定义于第 19 行

```csharp
public class ServerManager : IServerManager
```

服务器管理器

1、注册管理服务器配置

2、自动读取应用程序指定资源配置作为初始服务器配置

**说明 / 注意事项**

可继承此类做扩展，完成自定义功能，如Http、Redis、Rabbitmq等服务器地址管理

### 构造方法

| 名称 | 签名 | 说明 |
| --- | --- | --- |
| `ServerManager` | `public ServerManager(IApplication app, string? rsCode)` | 构造方法 |

**`ServerManager` 补充说明**

- `app`：应用程序实例
- `rsCode`：服务器配置资源编码，非空时自动读取

### 方法

#### `RegisterServer`

```csharp
IServerManager IServerManager.RegisterServer(IList<ServerDescriptor> servers)
```

注册服务器

1、确保“Workspace+Type+Code”唯一

2、重复注册以最后一个为准

- `servers`：服务器信息

**返回**：管理器自身，方便链式调用

#### `GetServer`

```csharp
ServerDescriptor? IServerManager.GetServer(IServerOptions options)
```

获取服务器信息

- `options`：服务器配置信息

---
