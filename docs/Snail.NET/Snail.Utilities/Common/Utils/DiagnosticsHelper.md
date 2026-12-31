---
layout: default
title: DiagnosticsHelper
parent: "Common / Utils"
ancestor: Snail.Utilities
nav_order: 3
---

> 源码 `src/Snail.Utilities/Common/Utils/DiagnosticsHelper.cs` · 1 个公开类型 / 2 个公开成员 · [返回包目录](../../README.html)

---

## 类 `DiagnosticsHelper`

> 命名空间 `Snail.Utilities.Common.Utils` · 定义于第 8 行

```csharp
public static class DiagnosticsHelper
```

诊断助手类

### 方法

#### `GetEntryMethod`

```csharp
public static MethodBase? GetEntryMethod(Type? excludeType)
```

获取执行入口方法；从`StackFrame` 执行堆栈中查找

- `excludeType`：排除的类型；即执行堆栈是在此类型时，跳过，继续往上游找

#### `GetEntryMethod`

```csharp
public static MethodBase? GetEntryMethod<Attr>(Type? excludeType, out Attr? attr) where Attr : Attribute
```

获取执行堆栈中有指定特性标记的方法

- 类型参数 `Attr`
- `excludeType`：排除的类型；即执行堆栈是在此类型时，跳过，继续往上游找
- `attr`

---
