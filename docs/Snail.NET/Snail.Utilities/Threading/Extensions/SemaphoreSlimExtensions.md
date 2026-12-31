---
layout: default
title: SemaphoreSlimExtensions
parent: "Threading / Extensions"
ancestor: Snail.Utilities
nav_order: 4
---

> 源码 `src/Snail.Utilities/Threading/Extensions/SemaphoreSlimExtensions.cs` · 1 个公开类型 / 1 个公开成员 · [返回包目录](../../README.html)

---

## 类 `SemaphoreSlimExtensions`

> 命名空间 `Snail.Utilities.Threading.Extensions` · 定义于第 5 行

```csharp
public static class SemaphoreSlimExtensions
```

`SemaphoreSlim`扩展方法，用于异步方法中做并发控制

### 方法

#### `Run`

```csharp
public static async Task<RunResult> Run(this SemaphoreSlim slim, Action action)
```

执行

- `slim`
- `action`

---
