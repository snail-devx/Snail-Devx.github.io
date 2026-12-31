---
layout: default
title: AsyncLocalExtensions
parent: "Threading / Extensions"
ancestor: Snail.Utilities
nav_order: 1
---

> 源码 `src/Snail.Utilities/Threading/Extensions/AsyncLocalExtensions.cs` · 1 个公开类型 / 1 个公开成员 · [返回包目录](../../README.html)

---

## 类 `AsyncLocalExtensions`

> 命名空间 `Snail.Utilities.Threading.Extensions` · 定义于第 5 行

```csharp
public static class AsyncLocalExtensions
```

`AsyncLocal{T}`对象扩展

### 方法

#### `GetOrSetValue`

```csharp
public static T GetOrSetValue<T>(this AsyncLocal<T> local, in Func<T> setFunc, in object? lockVar = null)
```

获取值，不存在则创建
1、创建时，内部加锁确保只创建一次

- 类型参数 `T`
- `local`
- `setFunc`：构建实例的委托
- `lockVar`：锁变量；值不存在时,加锁构建实例时使用；若传null，则锁local实例自身

---
