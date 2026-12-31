---
layout: default
title: RunContextExtensions
parent: "Common / Extensions"
ancestor: Snail.Abstractions
nav_order: 2
---

> 源码 `src/Snail.Abstractions/Common/Extensions/RunContextExtensions.cs` · 1 个公开类型 / 4 个公开成员 · [返回包目录](../../README.html)

---

## 类 `RunContextExtensions`

> 命名空间 `Snail.Abstractions.Common.Extensions` · 定义于第 6 行

```csharp
public static class RunContextExtensions
```

`RunContext`扩展方法

1、扩展一些抽象层所需的属性和方法，如遥测相关信息

### 属性

| 名称 | 签名 | 说明 |
| --- | --- | --- |
| `TraceId` | `public string TraceId => Default(context.Get<string>(CONTEXT_TraceId), context.ContextId)!` | trace_id；追踪Id |
| `SpanId` | `public string SpanId => context.ContextId` | span_id；操作id 1、封装此属性和标准分布式系统的追踪信息对齐，但从`ContextId`取值 |
| `ParentSpanId` | `public string? ParentSpanId => context.Get<string>(CONTEXT_ParentSpanId)` | parent_span_id；父级操作Id 1、用于分布式系统进行链路追踪使用 2、涉及到子操作时，在子的运行时上下文上传递 3、涉及到其他系统站点调用过来时，本站点操作挂载到传递过来的父级操作Id下 |

### 方法

#### `InitTelemetry`

```csharp
public RunContext InitTelemetry(string? traceId, string? parentSpanId)
```

初始化分布式追踪信息

- `traceId`：追踪id；为空将忽略
- `parentSpanId`：父级操作id；为空将忽略

---
