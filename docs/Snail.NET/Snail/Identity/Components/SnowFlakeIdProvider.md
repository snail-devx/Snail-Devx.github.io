---
layout: default
title: SnowFlakeIdProvider
parent: "Identity / Components"
ancestor: Snail
nav_order: 2
---

> 源码 `src/Snail/Identity/Components/SnowFlakeIdProvider.cs` · 1 个公开类型 / 2 个公开成员 · [返回包目录](../../README.html)

---

## 类 `SnowFlakeIdProvider`

> 命名空间 `Snail.Identity.Components` · 定义于第 13 行

```csharp
public sealed class SnowFlakeIdProvider : IIdProvider
```

雪花算法主键Id管理器

**说明 / 注意事项**

作为默认`IIdProvider`实现类

### 构造方法

| 名称 | 签名 | 说明 |
| --- | --- | --- |
| `SnowFlakeIdProvider` | `public SnowFlakeIdProvider(IApplication app)` | 构造方法 |

**`SnowFlakeIdProvider` 补充说明**

- `app`：应用程序实例

### 方法

#### `NewId`

```csharp
string IIdProvider.NewId(string? codeType, IServerOptions? server)
```

生成新的主键Id

- `codeType`：>编码类型；默认Default；Provider中可根据此做id区段区分；具体得看实现类是否支持
- `server`：服务器配置选项；为null提供程序自身做默认值处理，或者报错

---
