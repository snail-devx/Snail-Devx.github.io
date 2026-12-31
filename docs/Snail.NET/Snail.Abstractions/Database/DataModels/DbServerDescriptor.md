---
layout: default
title: DbServerDescriptor
parent: "Database / DataModels"
ancestor: Snail.Abstractions
nav_order: 4
---

> 源码 `src/Snail.Abstractions/Database/DataModels/DbServerDescriptor.cs` · 1 个公开类型 / 2 个公开成员 · [返回包目录](../../README.html)

---

## 类 `DbServerDescriptor`

> 命名空间 `Snail.Abstractions.Database.DataModels` · 定义于第 8 行

```csharp
public sealed class DbServerDescriptor : DbServerOptions, IDbServerOptions
```

数据库服务器描述器

### 属性

| 名称 | 签名 | 说明 |
| --- | --- | --- |
| `DbName` | `public required string DbName { init; get; }` | 数据库名称；真实物理数据库名称，注意某些数据库大小写敏感 |
| `Connection` | `public required string Connection { init; get; } }` | 数据库连接串 |

---
