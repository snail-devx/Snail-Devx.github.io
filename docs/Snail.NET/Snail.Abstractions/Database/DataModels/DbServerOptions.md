---
layout: default
title: DbServerOptions
parent: "Database / DataModels"
ancestor: Snail.Abstractions
nav_order: 5
---

> 源码 `src/Snail.Abstractions/Database/DataModels/DbServerOptions.cs` · 1 个公开类型 / 3 个公开成员 · [返回包目录](../../README.html)

---

## 类 `DbServerOptions`

> 命名空间 `Snail.Abstractions.Database.DataModels` · 定义于第 9 行

```csharp
public class DbServerOptions : IDbServerOptions
```

数据库服务器配置选项

### 属性

| 名称 | 签名 | 说明 |
| --- | --- | --- |
| `Workspace` | `public string? Workspace { init; get; }` | 所属工作空间 |
| `DbType` | `public required DbType DbType { init; get; }` | 数据库类型 |
| `DbCode` | `public required string DbCode { init; get; } }` | 数据库编码 |

---
