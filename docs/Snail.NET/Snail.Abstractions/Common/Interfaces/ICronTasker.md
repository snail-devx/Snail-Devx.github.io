---
layout: default
title: ICronTasker
parent: "Common / Interfaces"
ancestor: Snail.Abstractions
nav_order: 2
---

> 源码 `src/Snail.Abstractions/Common/Interfaces/ICronTasker.cs` · 1 个公开类型 / 5 个公开成员 · [返回包目录](../../README.html)

---

## 接口 `ICronTasker`

> 命名空间 `Snail.Abstractions.Common.Interfaces` · 定义于第 6 行

```csharp
public interface ICronTasker
```

接口约束：定时任务执行者

### 属性

| 名称 | 签名 | 说明 |
| --- | --- | --- |
| `Interval` | `public TimeSpan Interval { get; }` | 任务执行间隔，后期支持Cron表达式 |
| `Title` | `public string? Title => "定时任务"` | 定时任务执行者标题 用于记录操作日志；默认【定时任务】 |
| `TraceLog` | `public bool TraceLog => false` | 是否记录跟踪日志 默认false，为true时记录任务运行信息，如耗时情况、、、 |

### 方法

#### `Run`

```csharp
public Task? Run(CancellationToken cancellationToken)
```

运行任务

- `cancellationToken`：任务取消标记，用于判断当前定时任务是否取消/结束了

**返回**：若为同步操作，直接返回null；否则返回对应异步task，外部等待task执行完成后，再进行下一个执行间隔

#### `Stop`

```csharp
public Task? Stop()
```

停止运行任务时调用

默认无操作时，可忽略实现

**返回**：停止时若涉及异步操作，可返回异步task对象，外部会等待完成

---
