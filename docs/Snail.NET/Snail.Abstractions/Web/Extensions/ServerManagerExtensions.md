---
layout: default
title: ServerManagerExtensions
parent: "Web / Extensions"
ancestor: Snail.Abstractions
nav_order: 5
---

> 源码 `src/Snail.Abstractions/Web/Extensions/ServerManagerExtensions.cs` · 1 个公开类型 / 3 个公开成员 · [返回包目录](../../README.html)

---

## 类 `ServerManagerExtensions`

> 命名空间 `Snail.Abstractions.Web.Extensions` · 定义于第 8 行

```csharp
public static class ServerManagerExtensions
```

`IServerManager`扩展方法

### 方法

#### `GetServer`

```csharp
public static ServerDescriptor? GetServer(this IServerManager manager, string code)
```

获取服务器信息；workspace、type为null

- `manager`：HTTP管理器实例
- `code`：服务器编码

#### `GetServer`

```csharp
public static ServerDescriptor? GetServer(this IServerManager manager, string workspace, string code)
```

获取服务器信息；type为null

- `manager`：HTTP管理器实例
- `workspace`：服务器所在工作空间Key值
- `code`：服务器编码

#### `GetServer`

```csharp
public static ServerDescriptor? GetServer(this IServerManager manager, string workspace, string? type, string code)
```

获取服务器信息

- `manager`：HTTP管理器实例
- `workspace`：服务器所在工作空间Key值
- `type`：服务器类型；用于对多个服务器做分组用
- `code`：服务器编码

---
