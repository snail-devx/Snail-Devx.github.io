---
layout: default
title: CronTaskProxy
parent: "Common / DataModels"
ancestor: Snail.Abstractions
nav_order: 1
---

> 源码 `src/Snail.Abstractions/Common/DataModels/CronTaskProxy.cs` · 1 个公开类型 / 6 个公开成员 · [返回包目录](../../README.html)

---

## 类 `CronTaskProxy`

> 命名空间 `Snail.Abstractions.Common.DataModels` · 定义于第 7 行

```csharp
public sealed class CronTaskProxy : ICronTasker
```

定时任务代理：代理定时任务接口，方便创建定时任务执行器

### 构造方法

| 名称 | 签名 | 说明 |
| --- | --- | --- |
| `CronTaskProxy` | `public CronTaskProxy(TimeSpan interval, Func<CancellationToken, Task?> operate, string? title = null, bool traceLog = false)` | 构造方法 |

**`CronTaskProxy` 补充说明**

- `interval`：定时任务执行间隔
- `operate`：要执行的具体操作
- `title`：定时任务标题
- `traceLog`：是否记录跟踪日志

### 属性

| 名称 | 签名 | 说明 |
| --- | --- | --- |
| `Operate` | `public Func<CancellationToken, Task?> Operate { private init; get; }` | 要执行的操作 |
| `Interval` | `public TimeSpan Interval { private init; get; }` | 定时任务执行间隔 |
| `Title` | `public string? Title { private init; get; }` | 定时任务标题 |
| `TraceLog` | `public bool TraceLog { private init; get; }` | 是否记录跟踪日志 默认false，为true时记录任务运行信息，如耗时情况、、、 |

### 方法

#### `Run`

```csharp
Task? ICronTasker.Run(CancellationToken cancellationToken)
```

运行任务

- `cancellationToken`

---
