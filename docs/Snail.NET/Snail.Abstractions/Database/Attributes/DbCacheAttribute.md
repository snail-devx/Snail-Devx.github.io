---
layout: default
title: DbCacheAttribute
parent: "Database / Attributes"
ancestor: Snail.Abstractions
nav_order: 1
---

> 源码 `src/Snail.Abstractions/Database/Attributes/DbCacheAttribute.cs` · 1 个公开类型 / 5 个公开成员 · [返回包目录](../../README.html)

---

## 类 `DbCacheAttribute`

> 命名空间 `Snail.Abstractions.Database.Attributes` · 定义于第 11 行

```csharp
public sealed class DbCacheAttribute : Attribute
```

特性标签：数据库缓存

1、约束实体需要进行缓存，约束缓存类型等

2、配合`DbTableAttribute`

### 属性

| 名称 | 签名 | 说明 |
| --- | --- | --- |
| `Type` | `public DbCacheType Type { init; get; } = DbCacheType.ObjectCache` | 缓存类型：是对象缓存，还是哈希缓存 1、是对象缓存，还是哈希缓存 2、不传入则默认对象缓存 |
| `DataKeyPrefix` | `public string? DataKeyPrefix { init; get; }` | 缓存数据Key前缀 1、不传入则直接使用此属性的参数值 2、传入时，则基于“`DataKeyPrefix`+数据主键id构建缓存Key值 3、支持动态参数，从方法传入参数值动态构建 |
| `MasterKey` | `public string? MasterKey { init; get; }` | 缓存主Key：根据`Type`取值，此值意义不一样 1、在`ObjectCache`缓存时，目前忽略 2、在`HashCache`缓存时，为Hash缓存key |
| `ExpireSeconds` | `public int? ExpireSeconds { init; get; }` | 多少秒后过期 |
| `Analyzer` | `public string? Analyzer { init; get; } }` | 缓存分析器`IDbCacheAnalyzer`的依赖注入Key值 |

---
