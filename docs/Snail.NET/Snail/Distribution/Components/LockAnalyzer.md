---
layout: default
title: LockAnalyzer
parent: "Distribution / Components"
ancestor: Snail
nav_order: 2
---

> 源码 `src/Snail/Distribution/Components/LockAnalyzer.cs` · 1 个公开类型 / 1 个公开成员 · [返回包目录](../../README.html)

---

## 类 `LockAnalyzer`

> 命名空间 `Snail.Distribution.Components` · 定义于第 12 行

```csharp
public class LockAnalyzer : ILockAnalyzer
```

默认的`ILockAnalyzer`分析器实现

1、处理并发锁操作时的Key上的动态参数信息

2、配合`LockAspectAttribute`在进行并发锁操作干预

### 方法

#### `Analysis`

```csharp
void ILockAnalyzer.Analysis(ref string lockKey, ref string lockValue, IDictionary<string, object?>? parameters)
```

分析并发锁的key和value数据

- `lockKey`：并发锁Key值
- `lockValue`：并发锁Value值
- `parameters`：外部传入的已有参数字典；key为参数名、value为具体参数值

---
