---
layout: default
title: DelegateHelper
parent: "Common / Utils"
ancestor: Snail.Utilities
nav_order: 2
---

> 源码 `src/Snail.Utilities/Common/Utils/DelegateHelper.cs` · 1 个公开类型 / 40 个公开成员 · [返回包目录](../../README.html)

---

## 类 `DelegateHelper`

> 命名空间 `Snail.Utilities.Common.Utils` · 定义于第 6 行

```csharp
public static class DelegateHelper
```

委托助手类

1、支持运行Action和Func：Run、RunIf、RunAsync、RunIfAsync

### 方法

#### `Run`

```csharp
public static RunResult Run(Action action)
```

运行委托，捕捉异常

- `action`：要运行的委托

**返回**：运行结果对象

#### `Run`

```csharp
public static RunResult Run<T1>(Action<T1> action, T1 param1)
```

运行委托，捕捉异常

- 类型参数 `T1`：参数1类型
- `action`：要运行的委托
- `param1`：委托参数1

**返回**：运行结果对象

#### `Run`

```csharp
public static RunResult Run<T1, T2>(Action<T1, T2> action, T1 param1, T2 param2)
```

运行委托，捕捉异常

- 类型参数 `T1`：参数1类型
- 类型参数 `T2`：参数2类型
- `action`：要运行的委托
- `param1`：委托参数1
- `param2`：委托参数2

**返回**：运行结果对象

#### `Run`

```csharp
public static RunResult Run<T1, T2, T3>(Action<T1, T2, T3> action, T1 param1, T2 param2, T3 param3)
```

运行委托，捕捉异常

- 类型参数 `T1`：参数1类型
- 类型参数 `T2`：参数2类型
- 类型参数 `T3`：参数3类型
- `action`：要运行的委托
- `param1`：委托参数1
- `param2`：委托参数2
- `param3`：委托参数2

**返回**：运行结果对象

#### `Run`

```csharp
public static RunResult Run<T1, T2, T3, T4>(Action<T1, T2, T3, T4> action, T1 param1, T2 param2, T3 param3, T4 param4)
```

运行委托，捕捉异常

- 类型参数 `T1`：参数1类型
- 类型参数 `T2`：参数2类型
- 类型参数 `T3`：参数3类型
- 类型参数 `T4`：参数4类型
- `action`：要运行的委托
- `param1`：委托参数1
- `param2`：委托参数2
- `param3`：委托参数2
- `param4`：委托参数4

**返回**：运行结果对象

#### `RunIf`

```csharp
public static RunResult RunIf(bool condition, Action action)
```

运行委托，捕捉异常：`condition` 为true，才运行

- `condition`：断言条件
- `action`：要执行的委托

**返回**：运行结果对象；若不满足`condition`返回结果对象为false，但无异常对象

#### `RunIf`

```csharp
public static RunResult RunIf<T1>(bool condition, Action<T1> action, T1 param1)
```

运行委托，捕捉异常：`condition` 为true，才运行

- 类型参数 `T1`：参数1类型
- `condition`：断言条件
- `action`：要执行的委托
- `param1`：委托参数1

**返回**：运行结果对象；若不满足`condition`返回结果对象为false，但无异常对象

#### `RunIf`

```csharp
public static RunResult RunIf<T1, T2>(bool condition, Action<T1, T2> action, T1 param1, T2 param2)
```

运行委托，捕捉异常：`condition` 为true，才运行

- 类型参数 `T1`：参数1类型
- 类型参数 `T2`：参数2类型
- `condition`：断言条件
- `action`：要执行的委托
- `param1`：委托参数1
- `param2`：委托参数2

**返回**：运行结果对象；若不满足`condition`返回结果对象为false，但无异常对象

#### `RunIf`

```csharp
public static RunResult RunIf<T1, T2, T3>(bool condition, Action<T1, T2, T3> action, T1 param1, T2 param2, T3 param3)
```

运行委托，捕捉异常：`condition` 为true，才运行

- 类型参数 `T1`：参数1类型
- 类型参数 `T2`：参数2类型
- 类型参数 `T3`：参数3类型
- `condition`：断言条件
- `action`：要执行的委托
- `param1`：委托参数1
- `param2`：委托参数2
- `param3`：委托参数3

**返回**：运行结果对象；若不满足`condition`返回结果对象为false，但无异常对象

#### `RunIf`

```csharp
public static RunResult RunIf<T1, T2, T3, T4>(bool condition, Action<T1, T2, T3, T4> action, T1 param1, T2 param2, T3 param3, T4 param4)
```

运行委托，捕捉异常：`condition` 为true，才运行

- 类型参数 `T1`：参数1类型
- 类型参数 `T2`：参数2类型
- 类型参数 `T3`：参数3类型
- 类型参数 `T4`：参数4类型
- `condition`：断言条件
- `action`：要执行的委托
- `param1`：委托参数1
- `param2`：委托参数2
- `param3`：委托参数3
- `param4`：委托参数4

**返回**：运行结果对象；若不满足`condition`返回结果对象为false，但无异常对象

#### `Run`

```csharp
public static RunResult<R> Run<R>(Func<R> func)
```

运行委托，捕捉异常

- 类型参数 `R`：返回值类型
- `func`：要运行的委托

**返回**：运行结果对象

#### `Run`

```csharp
public static RunResult<R> Run<T1, R>(Func<T1, R> func, T1 param1)
```

运行委托，捕捉异常

- 类型参数 `T1`：参数1类型
- 类型参数 `R`：返回值类型
- `func`：要运行的委托
- `param1`：委托参数1

**返回**：运行结果对象

#### `Run`

```csharp
public static RunResult<R> Run<T1, T2, R>(Func<T1, T2, R> func, T1 param1, T2 param2)
```

运行委托，捕捉异常

- 类型参数 `T1`：参数1类型
- 类型参数 `T2`：参数2类型
- 类型参数 `R`：返回值类型
- `func`：要运行的委托
- `param1`：委托参数1
- `param2`：委托参数2

**返回**：运行结果对象

#### `Run`

```csharp
public static RunResult<R> Run<T1, T2, T3, R>(Func<T1, T2, T3, R> func, T1 param1, T2 param2, T3 param3)
```

运行委托，捕捉异常

- 类型参数 `T1`：参数1类型
- 类型参数 `T2`：参数2类型
- 类型参数 `T3`：参数3类型
- 类型参数 `R`：返回值类型
- `func`：要运行的委托
- `param1`：委托参数1
- `param2`：委托参数2
- `param3`：委托参数3

**返回**：运行结果对象

#### `Run`

```csharp
public static RunResult<R> Run<T1, T2, T3, T4, R>(Func<T1, T2, T3, T4, R> func, T1 param1, T2 param2, T3 param3, T4 param4)
```

运行委托，捕捉异常

- 类型参数 `T1`：参数1类型
- 类型参数 `T2`：参数2类型
- 类型参数 `T3`：参数3类型
- 类型参数 `T4`：参数4类型
- 类型参数 `R`：返回值类型
- `func`：要运行的委托
- `param1`：委托参数1
- `param2`：委托参数2
- `param3`：委托参数3
- `param4`：委托参数4

**返回**：运行结果对象

#### `RunIf`

```csharp
public static RunResult<R> RunIf<R>(bool condition, Func<R> func)
```

运行委托，捕捉异常：`condition` 为true，才运行

- 类型参数 `R`：返回值类型
- `condition`：判断条件
- `func`：要执行的委托

**返回**：运行结果对象；若不满足`condition`返回结果对象为false，但无异常对象

#### `RunIf`

```csharp
public static RunResult<R> RunIf<T1, R>(bool condition, Func<T1, R> func, T1 param1)
```

运行委托，捕捉异常：`condition` 为true，才运行

- 类型参数 `T1`：参数1类型
- 类型参数 `R`：返回值类型
- `condition`：判断条件
- `func`：要执行的委托
- `param1`：委托参数1

**返回**：运行结果对象；若不满足`condition`返回结果对象为false，但无异常对象

#### `RunIf`

```csharp
public static RunResult<R> RunIf<T1, T2, R>(bool condition, Func<T1, T2, R> func, T1 param1, T2 param2)
```

运行委托，捕捉异常：`condition` 为true，才运行

- 类型参数 `T1`：参数1类型
- 类型参数 `T2`：参数2类型
- 类型参数 `R`：返回值类型
- `condition`：判断条件
- `func`：要执行的委托
- `param1`：委托参数1
- `param2`：委托参数2

**返回**：运行结果对象；若不满足`condition`返回结果对象为false，但无异常对象

#### `RunIf`

```csharp
public static RunResult<R> RunIf<T1, T2, T3, R>(bool condition, Func<T1, T2, T3, R> func, T1 param1, T2 param2, T3 param3)
```

运行委托，捕捉异常：`condition` 为true，才运行

- 类型参数 `T1`：参数1类型
- 类型参数 `T2`：参数2类型
- 类型参数 `T3`：参数3类型
- 类型参数 `R`：返回值类型
- `condition`：判断条件
- `func`：要执行的委托
- `param1`：委托参数1
- `param2`：委托参数2
- `param3`：委托参数3

**返回**：运行结果对象；若不满足`condition`返回结果对象为false，但无异常对象

#### `RunIf`

```csharp
public static RunResult<R> RunIf<T1, T2, T3, T4, R>(bool condition, Func<T1, T2, T3, T4, R> func, T1 param1, T2 param2, T3 param3, T4 param4)
```

运行委托，捕捉异常：`condition` 为true，才运行

- 类型参数 `T1`：参数1类型
- 类型参数 `T2`：参数2类型
- 类型参数 `T3`：参数3类型
- 类型参数 `T4`：参数4类型
- 类型参数 `R`：返回值类型
- `condition`：判断条件
- `func`：要执行的委托
- `param1`：委托参数1
- `param2`：委托参数2
- `param3`：委托参数3
- `param4`：委托参数4

**返回**：运行结果对象；若不满足`condition`返回结果对象为false，但无异常对象

#### `RunAsync`

```csharp
public static async Task<RunResult> RunAsync(Func<Task> func)
```

运行委托，捕捉异常

- `func`：要运行的委托

**返回**：运行结果对象

#### `RunAsync`

```csharp
public static async Task<RunResult<R>> RunAsync<R>(Func<Task<R>> func)
```

运行委托，捕捉异常

- 类型参数 `R`：返回值类型
- `func`：要运行的委托

**返回**：运行结果对象

#### `RunAsync`

```csharp
public static async Task<RunResult> RunAsync<T1>(Func<T1, Task> func, T1 param1)
```

运行委托，捕捉异常

- 类型参数 `T1`：参数1类型
- `func`：要运行的委托
- `param1`：委托参数1

**返回**：运行结果对象

#### `RunAsync`

```csharp
public static async Task<RunResult<R>> RunAsync<T1, R>(Func<T1, Task<R>> func, T1 param1)
```

运行委托，捕捉异常

- 类型参数 `T1`：参数1类型
- 类型参数 `R`：返回值类型
- `func`：要运行的委托
- `param1`：委托参数1

**返回**：运行结果对象

#### `RunAsync`

```csharp
public static async Task<RunResult> RunAsync<T1, T2>(Func<T1, T2, Task> func, T1 param1, T2 param2)
```

运行委托，捕捉异常

- 类型参数 `T1`：参数1类型
- 类型参数 `T2`：参数2类型
- `func`：要运行的委托
- `param1`：委托参数1
- `param2`：委托参数2

**返回**：运行结果对象

#### `RunAsync`

```csharp
public static async Task<RunResult<R>> RunAsync<T1, T2, R>(Func<T1, T2, Task<R>> func, T1 param1, T2 param2)
```

运行委托，捕捉异常

- 类型参数 `T1`：参数1类型
- 类型参数 `T2`：参数2类型
- 类型参数 `R`：返回值类型
- `func`：要运行的委托
- `param1`：委托参数1
- `param2`：委托参数2

**返回**：运行结果对象

#### `RunAsync`

```csharp
public static async Task<RunResult> RunAsync<T1, T2, T3>(Func<T1, T2, T3, Task> func, T1 param1, T2 param2, T3 param3)
```

运行委托，捕捉异常

- 类型参数 `T1`：参数1类型
- 类型参数 `T2`：参数2类型
- 类型参数 `T3`：参数3类型
- `func`：要运行的委托
- `param1`：委托参数1
- `param2`：委托参数2
- `param3`：委托参数3

**返回**：运行结果对象

#### `RunAsync`

```csharp
public static async Task<RunResult<R>> RunAsync<T1, T2, T3, R>(Func<T1, T2, T3, Task<R>> func, T1 param1, T2 param2, T3 param3)
```

运行委托，捕捉异常

- 类型参数 `T1`：参数1类型
- 类型参数 `T2`：参数2类型
- 类型参数 `T3`：参数3类型
- 类型参数 `R`：返回值类型
- `func`：要运行的委托
- `param1`：委托参数1
- `param2`：委托参数2
- `param3`：委托参数3

**返回**：运行结果对象

#### `RunAsync`

```csharp
public static async Task<RunResult> RunAsync<T1, T2, T3, T4>(Func<T1, T2, T3, T4, Task> func, T1 param1, T2 param2, T3 param3, T4 param4)
```

运行委托，捕捉异常

- 类型参数 `T1`：参数1类型
- 类型参数 `T2`：参数2类型
- 类型参数 `T3`：参数3类型
- 类型参数 `T4`：参数4类型
- `func`：要运行的委托
- `param1`：委托参数1
- `param2`：委托参数2
- `param3`：委托参数3
- `param4`：委托参数4

**返回**：运行结果对象

#### `RunAsync`

```csharp
public static async Task<RunResult<R>> RunAsync<T1, T2, T3, T4, R>(Func<T1, T2, T3, T4, Task<R>> func, T1 param1, T2 param2, T3 param3, T4 param4)
```

运行委托，捕捉异常

- 类型参数 `T1`：参数1类型
- 类型参数 `T2`：参数2类型
- 类型参数 `T3`：参数3类型
- 类型参数 `T4`：参数4类型
- 类型参数 `R`：返回值类型
- `func`：要运行的委托
- `param1`：委托参数1
- `param2`：委托参数2
- `param3`：委托参数3
- `param4`：委托参数4

**返回**：运行结果对象

#### `RunIfAsync`

```csharp
public static async Task<RunResult> RunIfAsync(bool condition, Func<Task> func)
```

运行委托，捕捉异常：`condition` 为true，才运行

- `condition`：判断条件
- `func`：要执行的委托

**返回**：运行结果对象；若不满足`condition`返回结果对象为false，但无异常对象

#### `RunIfAsync`

```csharp
public static async Task<RunResult<R>> RunIfAsync<R>(bool condition, Func<Task<R>> func)
```

运行委托，捕捉异常：`condition` 为true，才运行

- 类型参数 `R`：返回值类型
- `condition`：判断条件
- `func`：要执行的委托

**返回**：运行结果对象；若不满足`condition`返回结果对象为false，但无异常对象

#### `RunIfAsync`

```csharp
public static async Task<RunResult> RunIfAsync<T1>(bool condition, Func<T1, Task> func, T1 param1)
```

运行委托，捕捉异常：`condition` 为true，才运行

- 类型参数 `T1`：参数1类型
- `condition`：判断条件
- `func`：要执行的委托
- `param1`：委托参数1

**返回**：运行结果对象；若不满足`condition`返回结果对象为false，但无异常对象

#### `RunIfAsync`

```csharp
public static async Task<RunResult<R>> RunIfAsync<T1, R>(bool condition, Func<T1, Task<R>> func, T1 param1)
```

运行委托，捕捉异常：`condition` 为true，才运行

- 类型参数 `T1`：参数1类型
- 类型参数 `R`：返回值类型
- `condition`：判断条件
- `func`：要执行的委托
- `param1`：委托参数1

**返回**：运行结果对象；若不满足`condition`返回结果对象为false，但无异常对象

#### `RunIfAsync`

```csharp
public static async Task<RunResult> RunIfAsync<T1, T2>(bool condition, Func<T1, T2, Task> func, T1 param1, T2 param2)
```

运行委托，捕捉异常：`condition` 为true，才运行

- 类型参数 `T1`：参数1类型
- 类型参数 `T2`：参数2类型
- `condition`：判断条件
- `func`：要执行的委托
- `param1`：委托参数1
- `param2`：委托参数2

**返回**：运行结果对象；若不满足`condition`返回结果对象为false，但无异常对象

#### `RunIfAsync`

```csharp
public static async Task<RunResult<R>> RunIfAsync<T1, T2, R>(bool condition, Func<T1, T2, Task<R>> func, T1 param1, T2 param2)
```

运行委托，捕捉异常：`condition` 为true，才运行

- 类型参数 `T1`：参数1类型
- 类型参数 `T2`：参数2类型
- 类型参数 `R`：返回值类型
- `condition`：判断条件
- `func`：要执行的委托
- `param1`：委托参数1
- `param2`：委托参数2

**返回**：运行结果对象；若不满足`condition`返回结果对象为false，但无异常对象

#### `RunIfAsync`

```csharp
public static async Task<RunResult> RunIfAsync<T1, T2, T3>(bool condition, Func<T1, T2, T3, Task> func, T1 param1, T2 param2, T3 param3)
```

运行委托，捕捉异常：`condition` 为true，才运行

- 类型参数 `T1`：参数1类型
- 类型参数 `T2`：参数2类型
- 类型参数 `T3`：参数3类型
- `condition`：判断条件
- `func`：要执行的委托
- `param1`：委托参数1
- `param2`：委托参数2
- `param3`：委托参数3

**返回**：运行结果对象；若不满足`condition`返回结果对象为false，但无异常对象

#### `RunIfAsync`

```csharp
public static async Task<RunResult<R>> RunIfAsync<T1, T2, T3, R>(bool condition, Func<T1, T2, T3, Task<R>> func, T1 param1, T2 param2, T3 param3)
```

运行委托，捕捉异常：`condition` 为true，才运行

- 类型参数 `T1`：参数1类型
- 类型参数 `T2`：参数2类型
- 类型参数 `T3`：参数3类型
- 类型参数 `R`：返回值类型
- `condition`：判断条件
- `func`：要执行的委托
- `param1`：委托参数1
- `param2`：委托参数2
- `param3`：委托参数3

**返回**：运行结果对象；若不满足`condition`返回结果对象为false，但无异常对象

#### `RunIfAsync`

```csharp
public static async Task<RunResult> RunIfAsync<T1, T2, T3, T4>(bool condition, Func<T1, T2, T3, T4, Task> func, T1 param1, T2 param2, T3 param3, T4 param4)
```

运行委托，捕捉异常：`condition` 为true，才运行

- 类型参数 `T1`：参数1类型
- 类型参数 `T2`：参数2类型
- 类型参数 `T3`：参数3类型
- 类型参数 `T4`：参数3类型
- `condition`：判断条件
- `func`：要执行的委托
- `param1`：委托参数1
- `param2`：委托参数2
- `param3`：委托参数3
- `param4`：委托参数4

**返回**：运行结果对象；若不满足`condition`返回结果对象为false，但无异常对象

#### `RunIfAsync`

```csharp
public static async Task<RunResult<R>> RunIfAsync<T1, T2, T3, T4, R>(bool condition, Func<T1, T2, T3, T4, Task<R>> func, T1 param1, T2 param2, T3 param3, T4 param4)
```

运行委托，捕捉异常：`condition` 为true，才运行

- 类型参数 `T1`：参数1类型
- 类型参数 `T2`：参数2类型
- 类型参数 `T3`：参数3类型
- 类型参数 `T4`：参数3类型
- 类型参数 `R`：返回值类型
- `condition`：判断条件
- `func`：要执行的委托
- `param1`：委托参数1
- `param2`：委托参数2
- `param3`：委托参数3
- `param4`：委托参数4

**返回**：运行结果对象；若不满足`condition`返回结果对象为false，但无异常对象

---
