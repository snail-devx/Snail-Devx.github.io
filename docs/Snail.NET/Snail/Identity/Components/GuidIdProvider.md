---
layout: default
title: GuidIdProvider
parent: "Identity / Components"
ancestor: Snail
nav_order: 1
---

> 源码 `src/Snail/Identity/Components/GuidIdProvider.cs` · 1 个公开类型 / 1 个公开成员 · [返回包目录](../../README.html)

---

## 类 `GuidIdProvider`

> 命名空间 `Snail.Identity.Components` · 定义于第 11 行

```csharp
public sealed class GuidIdProvider : IIdProvider
```

Guid主键Id管理器

**说明 / 注意事项**

作为依赖注入组件，Key，单例对外提供

### 方法

#### `NewId`

```csharp
string IIdProvider.NewId(string? codeType, IServerOptions? server)
```

生成新的主键Id

- `codeType`：>编码类型；默认Default；Provider中可根据此做id区段区分；具体得看实现类是否支持
- `server`：服务器配置选项；为null提供程序自身做默认值处理，或者报错

---
