---
layout: default
title: SnowFlakeIdWorker
parent: "Identity / Components"
ancestor: Snail
nav_order: 3
---

> 源码 `src/Snail/Identity/Components/SnowFlakeIdWorker.cs` · 1 个公开类型 / 3 个公开成员 · [返回包目录](../../README.html)

---

## 类 `SnowFlakeIdWorker`

> 命名空间 `Snail.Identity.Components` · 定义于第 8 行

```csharp
public sealed class SnowFlakeIdWorker
```

Id生成器

1、参照自工作代码：LeadingCloud.Framework.Id.IdWorker

2、后期支持外部指定`_twEpoch`值

### 构造方法

| 名称 | 签名 | 说明 |
| --- | --- | --- |
| `SnowFlakeIdWorker` | `public SnowFlakeIdWorker(long datacenterId, long workerId)` | 构造 |

**`SnowFlakeIdWorker` 补充说明**

- `datacenterId`：机器
- `workerId`：应用

### 方法

#### `NextId`

```csharp
public long NextId()
```

下一个id

#### `GenerateId`

```csharp
public long GenerateId(DateTime datetime)
```

生成指定时间的ID，用于判断日期

---
