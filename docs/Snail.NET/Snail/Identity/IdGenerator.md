---
layout: default
title: IdGenerator
parent: Identity
ancestor: Snail
nav_order: 2
---

> 源码 `src/Snail/Identity/IdGenerator.cs` · 1 个公开类型 / 2 个公开成员 · [返回包目录](../README.html)

---

## 类 `IdGenerator`

> 命名空间 `Snail.Identity` · 定义于第 11 行

```csharp
public sealed class IdGenerator : IIdGenerator
```

主键Id生成器

### 构造方法

| 名称 | 签名 | 说明 |
| --- | --- | --- |
| `IdGenerator` | `public IdGenerator([Inject(Required = true)] IDIManager di, IServerOptions? server, IIdProvider? provider = null)` | 构造方法 |

**`IdGenerator` 补充说明**

- `di`
- `server`：用于生成主键Id的服务器地址，和`IIdProvider`配合
- `provider`：主键Id提供程序，负责进行id生成具体实现；为null则采用默认的

### 方法

#### `NewId`

```csharp
string IIdGenerator.NewId(string? codeType)
```

生成新的主键Id

- `codeType`：>编码类型；默认Default；Provider中可根据此做id区段区分；具体得看实现类是否支持

**返回**：新的主键Id值

---
