---
layout: default
title: ApplicationExtensions
parent: "Identity / Extensions"
ancestor: Snail.Abstractions
nav_order: 1
---

> 源码 `src/Snail.Abstractions/Identity/Extensions/ApplicationExtensions.cs` · 1 个公开类型 / 1 个公开成员 · [返回包目录](../../README.html)

---

## 类 `ApplicationExtensions`

> 命名空间 `Snail.Abstractions.Identity.Extensions` · 定义于第 8 行

```csharp
public static class ApplicationExtensions
```

`Identity`针对`IApplication`扩展方法

### 方法

#### `NewId`

```csharp
public string NewId(string codeType)
```

生成新的主键Id

1、采用默认的`IIdProvider`实现类进行生成，且`IServerOptions`传null

2、构建`IIdProvider`时使用`Services`根服务实例

- `codeType`

---
