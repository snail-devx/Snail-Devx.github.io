---
layout: default
title: DbManager
parent: Database
ancestor: Snail
nav_order: 3
---

> 源码 `src/Snail/Database/DbManager.cs` · 1 个公开类型 / 4 个公开成员 · [返回包目录](../README.html)

---

## 类 `DbManager`

> 命名空间 `Snail.Database` · 定义于第 17 行

```csharp
public sealed class DbManager : IDbManager
```

数据库管理器：维护服务器地址

### 构造方法

| 名称 | 签名 | 说明 |
| --- | --- | --- |
| `DbManager` | `public DbManager(IApplication app)` | 构造方法 |

**`DbManager` 补充说明**

- `app`：应用程序实例

### 方法

#### `RegisterServer`

```csharp
IDbManager IDbManager.RegisterServer(IList<DbServerDescriptor> descriptors)
```

注册服务器

1、确保“Workspace+DbType+DbCode”唯一

2、重复注册以最后一个为准

- `descriptors`：服务器信息

**返回**：管理器自身，方便链式调用

#### `GetServer`

```csharp
DbServerDescriptor? IDbManager.GetServer(IDbServerOptions options, bool isReadonly, bool null2Error)
```

获取服务器信息

- `options`：服务器配置信息
- `isReadonly`：是否是获取只读数据库服务器配置
- `null2Error`：为null时是否报错

#### `TryGetServer`

```csharp
bool IDbManager.TryGetServer(string? workspace, string dbCode, out DbServerDescriptor? server)
```

尝试获取服务器信息

1、在仅知道`workspace`和`dbCode`时

2、取服务器信息中，第一个匹配`workspace`和`dbCode`的服务器信息

- `workspace`：服务器所属工作空间
- `dbCode`：数据库编码
- `server`：out参数：匹配到的服务器信息

**返回**：匹配到了返回true；否则false

---
