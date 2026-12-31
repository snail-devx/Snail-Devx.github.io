---
layout: default
title: LockerAttribute
parent: "Distribution / Attributes"
ancestor: Snail.Abstractions
nav_order: 3
---

> 源码 `src/Snail.Abstractions/Distribution/Attributes/LockerAttribute.cs` · 1 个公开类型 / 0 个公开成员 · [返回包目录](../../README.html)

---

## 类 `LockerAttribute`

> 命名空间 `Snail.Abstractions.Distribution.Attributes` · 定义于第 13 行

```csharp
public sealed class LockerAttribute : AccessorAttribute<ILocker, ILockProvider>
```

特性标签：分布式锁 注入器

1、用于依赖注入自动构建`ICacher`实例

2、配置`ILockProvider`参数注入Key，动态构建实例作为`ILocker`构造方法参数值传入

3、暂时不集成服务器地址配置选项参数注入

---
