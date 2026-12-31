---
layout: default
title: DbProvider
parent: "Database / Components"
ancestor: Snail
nav_order: 6
---

> 源码 `src/Snail/Database/Components/DbProvider.cs` · 1 个公开类型 / 3 个公开成员 · [返回包目录](../../README.html)

---

## 类 `DbProvider`

> 命名空间 `Snail.Database.Components` · 定义于第 10 行

```csharp
public abstract class DbProvider
```

数据库提供程序基类

1、存储数据库服务器配置等基础信息；纯粹为了复用代码

2、不继承`IDbProvider`，本身不做实现，继承意义不大

### 构造方法

| 名称 | 签名 | 说明 |
| --- | --- | --- |
| `DbProvider` | `public DbProvider(IDbServerOptions server)` | 构造方法 |

**`DbProvider` 补充说明**

- `server`

### 属性

| 名称 | 签名 | 说明 |
| --- | --- | --- |
| `DbManager` | `protected IDbManager DbManager { init; get; } = null!` | 数据库管理器 |

### 字段

| 名称 | 签名 | 说明 |
| --- | --- | --- |
| `DbServer` | `protected readonly IDbServerOptions DbServer` | 服务器配置选项 |

---
