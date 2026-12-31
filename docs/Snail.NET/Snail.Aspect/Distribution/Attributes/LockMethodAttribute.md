---
layout: default
title: LockMethodAttribute
parent: "Distribution / Attributes"
ancestor: Snail.Aspect
nav_order: 6
---

> 源码 `src/Snail.Aspect/Distribution/Attributes/LockMethodAttribute.cs` · 1 个公开类型 / 3 个公开成员 · [返回包目录](../../README.html)

---

## 类 `LockMethodAttribute`

> 命名空间 `Snail.Aspect.Distribution.Attributes` · 定义于第 11 行

```csharp
public sealed class LockMethodAttribute : Attribute
```

特性标签：并发锁方法，标记此方法中代码执行时进行并发锁控制

1、配合`LockAspectAttribute`使用，可指定并发的Key等信息

2、配合`ExpireAttribute`使用，可在加锁时指定过期时间，避免死锁

### 属性

| 名称 | 签名 | 说明 |
| --- | --- | --- |
| `Key` | `public required string Key { init; get; }` | 加锁的Key；确保唯一 1、支持从方法参数上进行动态key构建，如 "/api/x/{orgId}" 则orgId为方法参数名，自动取值做替换 2、支持动态参数，从方法传入参数值动态构建 |
| `Value` | `public required string Value { init; get; }` | 锁的值 1、在释放锁时使用；只有值正确才能被释放掉 2、支持动态参数，从方法传入参数值动态构建 |
| `TryCount` | `public uint TryCount { init; get; } }` | 本次加锁尝试失败的最大重试次数 1、为0则表示不尝试等待加锁，互斥锁；最大重试400次 2、每次重试间隔100ms |

---
