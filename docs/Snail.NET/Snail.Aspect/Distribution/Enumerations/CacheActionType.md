---
layout: default
title: CacheActionType
parent: "Distribution / Enumerations"
ancestor: Snail.Aspect
nav_order: 1
---

> 源码 `src/Snail.Aspect/Distribution/Enumerations/CacheActionType.cs` · 1 个公开类型 / 4 个公开成员 · [返回包目录](../../README.html)

---

## 枚举 `CacheActionType`

> 命名空间 `Snail.Aspect.Distribution.Enumerations` · 定义于第 6 行

```csharp
public enum CacheActionType
```

枚举：缓存操作类型

### 枚举值

| 名称 | 签名 | 说明 |
| --- | --- | --- |
| `Load` | `Load = 10` | 基于传入key加载缓存 1、若key在缓存中不存在，则执行方法得到的新数据 2、最后将缓存数据+新数据合并返回 |
| `LoadSave` | `LoadSave = 11` | 基于传入key加载缓存，取到的新数据自动save保存到缓存中 1、若key在缓存中不存在，则将执行方法得到的新数据save到缓存中 2、最后将缓存数据+新数据合并返回 |
| `Save` | `Save = 20` | 保存缓存；将执行方法得到的数据save的缓存中 |
| `Delete` | `Delete = 30` | 删除缓存；方法执行完成后，从缓存中删除key对应数据 |

---
