---
layout: default
title: TimerHelper
parent: "Common / Utils"
ancestor: Snail.Utilities
nav_order: 7
---

> 源码 `src/Snail.Utilities/Common/Utils/TimerHelper.cs` · 1 个公开类型 / 2 个公开成员 · [返回包目录](../../README.html)

---

## 类 `TimerHelper`

> 命名空间 `Snail.Utilities.Common.Utils` · 定义于第 9 行

```csharp
public static class TimerHelper
```

定时器助手类

1、封装`Timer`

### 方法

#### `Start`

```csharp
public static Timer Start(double interval, Action action, bool runRightNow = true)
```

启动运行一个定时器

- `interval`：定时器间隔多少ms再次执行
- `action`：定时执行的业务操作
- `runRightNow`：是否立马执行一次`action`

**返回**：构建的定时器对象

#### `Start`

```csharp
public static Timer Start(TimeSpan interval, Action action, bool runRightNow = true)
```

启动运行一个定时器

- `interval`：定时器间隔多少ms再次执行
- `action`：定时执行的业务操作
- `runRightNow`：是否立马执行一次`action`

**返回**：构建的定时器对象

---
