---
layout: default
title: RedisManager
parent: Snail.Redis
ancestor: Snail.Redis
nav_order: 3
---

> 源码 `src/Snail.Redis/RedisManager.cs` · 1 个公开类型 / 2 个公开成员 · [返回包目录](README.html)

---

## 类 `RedisManager`

> 命名空间 `Snail.Redis` · 定义于第 16 行

```csharp
public sealed class RedisManager : ServerManager
```

Redis服务器管理器

### 构造方法

| 名称 | 签名 | 说明 |
| --- | --- | --- |
| `RedisManager` | `public RedisManager(IApplication app) : base(app, rsCode: "redis")` | 构造方法；强制使用 rsCode为“redis”的配置资源 |

**`RedisManager` 补充说明**

- `app`：应用程序实例

### 方法

#### `GetDatabase`

```csharp
public IDatabase GetDatabase(IServerOptions server, int dbIndex)
```

获取redis数据库

- `server`：服务器配置选项
- `dbIndex`：数据库索引，从0开始

---
