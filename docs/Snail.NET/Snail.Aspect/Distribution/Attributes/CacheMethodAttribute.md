---
layout: default
title: CacheMethodAttribute
parent: "Distribution / Attributes"
ancestor: Snail.Aspect
nav_order: 3
---

> 源码 `src/Snail.Aspect/Distribution/Attributes/CacheMethodAttribute.cs` · 3 个公开类型 / 5 个公开成员 · [返回包目录](../../README.html)

---

## 类 `CacheMethodBase`

> 命名空间 `Snail.Aspect.Distribution.Attributes` · 定义于第 11 行

```csharp
public abstract class CacheMethodBase : Attribute
```

缓存方法基类

抽取通用信息，方便派生类使用

派生类型：`CacheMethodAttribute`和`CacheMethodAttribute{T}`

### 属性

| 名称 | 签名 | 说明 |
| --- | --- | --- |
| `Type` | `public CacheType Type { init; get; } = CacheType.ObjectCache` | 缓存类型：是对象缓存，还是哈希缓存 1、是对象缓存，还是哈希缓存 2、不传入则默认对象缓存 |
| `Action` | `public CacheActionType Action { init; get; } = CacheActionType.Load` | 缓存操作类型 1、`Load`：传入缓存key，取到了则直接返回；取不到再执行方法代码取新数据；若传入多key，则自动过滤取到的，最后再合并 2、`LoadSave`：传入缓存key，取到了则直接返回；取不到再执行方法代码取新数据并加入缓存；若传入多key，则自动过滤取到的 3、`Save`：方法返回数据，自动加入缓存中 4、`Delete`：传入的缓存Key，执行完方法后自动删除 5、不传入则默认Load |
| `DataKeyPrefix` | `public string? DataKeyPrefix { init; get; }` | 缓存数据Key前缀 1、不传入则直接使用此属性的参数值 2、传入时，则基于“`DataKeyPrefix`+`CacheKeyAttribute`标记参数值”；若方法参数为批量数组，则循环每个元素做构建 3、支持动态参数，从方法传入参数值动态构建 |
| `MasterKey` | `public string? MasterKey { init; get; } }` | 缓存主Key：根据`Type`取值，此值意义不一样 1、在`ObjectCache`缓存时，目前忽略 2、在`HashCache`缓存时，为Hash缓存key |

---

## 类 `CacheMethodAttribute`

> 命名空间 `Snail.Aspect.Distribution.Attributes` · 定义于第 50 行

```csharp
public sealed class CacheMethodAttribute : CacheMethodBase
```

属性标签：缓存方法，标记此方法要进行缓存操作

1、配合`CacheKeyAttribute`使用，可指定缓存数据Key

2、配合`ExpireAttribute`使用，可在保存缓存时，指定缓存过期时间

### 属性

| 名称 | 签名 | 说明 |
| --- | --- | --- |
| `DataType` | `public required Type DataType { init; get; } }` | 缓存数据类型； 1、必传，基于此分析缓存数据类型 2、最初想基于方法返回值分析，这样限制太多，且分析得不一定准确 |

---

## 类 `CacheMethodAttribute`

> 命名空间 `Snail.Aspect.Distribution.Attributes` · 定义于第 67 行

```csharp
public sealed class CacheMethodAttribute<T> : CacheMethodBase
```

属性标签：缓存方法，标记此方法要进行缓存操作

1、配合`CacheKeyAttribute`使用，可指定缓存数据Key

2、配合`ExpireAttribute`使用，可在保存缓存时，指定缓存过期时间

- 类型参数 `T`：缓存数据类型；用其重写`DataType`值

---
