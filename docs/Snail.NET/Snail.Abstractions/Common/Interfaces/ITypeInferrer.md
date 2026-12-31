---
layout: default
title: ITypeInferrer
parent: "Common / Interfaces"
ancestor: Snail.Abstractions
nav_order: 5
---

> 源码 `src/Snail.Abstractions/Common/Interfaces/ITypeInferrer.cs` · 1 个公开类型 / 0 个公开成员 · [返回包目录](../../README.html)

---

## 接口 `ITypeInferrer`

> 命名空间 `Snail.Abstractions.Common.Interfaces` · 定义于第 7 行

```csharp
public interface ITypeInferrer
```

接口约束：类型推断器

1、根据数据特征（如key、value）推测属于哪个类型

2、如反序列化数据到类型为abstract/interface的属性字段时，需要得到实际数据类型才能反序列化成功

---
