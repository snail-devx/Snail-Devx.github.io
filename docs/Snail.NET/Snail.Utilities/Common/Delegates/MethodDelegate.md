---
layout: default
title: MethodDelegate
parent: "Common / Delegates"
ancestor: Snail.Utilities
nav_order: 1
---

> 源码 `src/Snail.Utilities/Common/Delegates/MethodDelegate.cs` · 1 个公开类型 / 0 个公开成员 · [返回包目录](../../README.html)

---

## 委托 `MethodDelegate`

> 命名空间 `Snail.Utilities.Common.Delegates` · 定义于第 13 行

```csharp
public delegate object? MethodDelegate(object? instance, params object[] args)
```

方法调用委托

1、配合`CreateDelegate`方法使用

- `instance`：方法所属实例，静态方法传null即可
- `args`：方法调用时所传递的参数

**返回**：方法返回值，若方法为void，则返回值强制为null

---
