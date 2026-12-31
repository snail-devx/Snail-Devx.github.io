---
layout: default
title: ActionAttributeTask
parent: DataModels
ancestor: Snail.WebApp
nav_order: 1
---

> 源码 `src/Snail.WebApp/DataModels/ActionAttributeTask.cs` · 1 个公开类型 / 0 个公开成员 · [返回包目录](../README.html)

---

## 记录 `ActionAttributeTask`

> 命名空间 `Snail.WebApp.DataModels` · 定义于第 12 行

```csharp
public record ActionAttributeTask<T>(T? Attr, Func<Task?> Task, Func<bool>? Predicate = null) where T : IActionAttribute
```

记录：API动作标签任务

- 类型参数 `T`
- `Attr`：API动作特性标签：`Disabled`为false时，才执行`Task`任务
- `Task`：要执行的任务委托：返回若为非null的Task时，则需要等待执行
- `Predicate`：例外断言条件：非null时执行返回true后，再执行`Task`任务

---
