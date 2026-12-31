---
layout: default
title: DbManagerExtensions
parent: "Database / Extensions"
ancestor: Snail.Abstractions
nav_order: 1
---

> 源码 `src/Snail.Abstractions/Database/Extensions/DbManagerExtensions.cs` · 1 个公开类型 / 3 个公开成员 · [返回包目录](../../README.html)

---

## 类 `DbManagerExtensions`

> 命名空间 `Snail.Abstractions.Database.Extensions` · 定义于第 9 行

```csharp
public static class DbManagerExtensions
```

`IDbManager`扩展方法

### 方法

#### `GetServer`

```csharp
public static DbServerDescriptor? GetServer(this IDbManager manager, string dbCode, DbType dbType)
```

获取服务器信息：workspace 为null

- `manager`：数据库管理器实例
- `dbCode`：数据库编码
- `dbType`：数据库类型

#### `GetServer`

```csharp
public static DbServerDescriptor? GetServer(this IDbManager manager, string? workspace, string dbCode, DbType dbType)
```

获取服务器信息

- `manager`：数据库管理器实例
- `workspace`：数据库服务器所属工作空间
- `dbCode`：数据库编码
- `dbType`：数据库类型

#### `TryGetServer`

```csharp
public static bool TryGetServer(this IDbManager manager, string dbCode, out DbServerDescriptor? server)
```

尝试获取服务器信息：workspace为null

1、在仅知道`dbCode`时

2、取服务器信息中，第一个匹配workspace为null，`dbCode`的服务器信息

- `manager`
- `dbCode`
- `server`

---
