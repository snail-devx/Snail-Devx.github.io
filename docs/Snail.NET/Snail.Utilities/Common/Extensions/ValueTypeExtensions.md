---
layout: default
title: ValueTypeExtensions
parent: "Common / Extensions"
ancestor: Snail.Utilities
nav_order: 13
---

> 源码 `src/Snail.Utilities/Common/Extensions/ValueTypeExtensions.cs` · 1 个公开类型 / 20 个公开成员 · [返回包目录](../../README.html)

---

## 类 `ValueTypeExtensions`

> 命名空间 `Snail.Utilities.Common.Extensions` · 定义于第 7 行

```csharp
public static class ValueTypeExtensions
```

值类型 扩展方法：如bool、int、、、

### 方法

#### `Run`

```csharp
public void Run(Action action)
```

`value`为ture时，执行`action`

- `action`：要执行的委托

#### `Run`

```csharp
public void Run<T1>(Action<T1> action, T1 param1)
```

`value`为ture时，执行`action`

- 类型参数 `T1`：参数1类型
- `action`：要执行的委托
- `param1`：委托参数1

#### `Run`

```csharp
public void Run<T1, T2>(Action<T1, T2> action, T1 param1, T2 param2)
```

`value`为ture时，执行`action`

- 类型参数 `T1`：参数1类型
- 类型参数 `T2`：参数2类型
- `action`：要执行的委托
- `param1`：委托参数1
- `param2`：委托参数2

#### `Run`

```csharp
public void Run<T1, T2, T3>(Action<T1, T2, T3> action, T1 param1, T2 param2, T3 param3)
```

`value`为ture时，执行`action`

- 类型参数 `T1`：参数1类型
- 类型参数 `T2`：参数2类型
- 类型参数 `T3`：参数3类型
- `action`：要执行的委托
- `param1`：委托参数1
- `param2`：委托参数2
- `param3`：委托参数3

#### `Run`

```csharp
public void Run<T1, T2, T3, T4>(Action<T1, T2, T3, T4> action, T1 param1, T2 param2, T3 param3, T4 param4)
```

`value`为ture时，执行`action`

- 类型参数 `T1`：参数1类型
- 类型参数 `T2`：参数2类型
- 类型参数 `T3`：参数3类型
- 类型参数 `T4`：参数4类型
- `action`：要执行的委托
- `param1`：委托参数1
- `param2`：委托参数2
- `param3`：委托参数3
- `param4`：委托参数4

#### `Run`

```csharp
public R? Run<R>(Func<R> func)
```

`value`为ture时，执行`func`

- 类型参数 `R`：返回值类型
- `func`：要执行的委托

**返回**：执行结果；`value`为false时，default值

#### `Run`

```csharp
public R? Run<T1, R>(Func<T1, R> func, T1 param1)
```

`value`为ture时，执行`func`

- 类型参数 `T1`：参数1类型
- 类型参数 `R`：返回值类型
- `func`：要执行的委托
- `param1`：委托参数1

**返回**：执行结果；`value`为false时，default值

#### `Run`

```csharp
public R? Run<T1, T2, R>(Func<T1, T2, R> func, T1 param1, T2 param2)
```

`value`为ture时，执行`func`

- 类型参数 `T1`：参数1类型
- 类型参数 `T2`：参数2类型
- 类型参数 `R`：返回值类型
- `func`：要执行的委托
- `param1`：委托参数1
- `param2`：委托参数2

**返回**：执行结果；`value`为false时，default值

#### `Run`

```csharp
public R? Run<T1, T2, T3, R>(Func<T1, T2, T3, R> func, T1 param1, T2 param2, T3 param3)
```

`value`为ture时，执行`func`

- 类型参数 `T1`：参数1类型
- 类型参数 `T2`：参数2类型
- 类型参数 `T3`：参数3类型
- 类型参数 `R`：返回值类型
- `func`：要执行的委托
- `param1`：委托参数1
- `param2`：委托参数2
- `param3`：委托参数3

**返回**：执行结果；`value`为false时，default值

#### `Run`

```csharp
public R? Run<T1, T2, T3, T4, R>(Func<T1, T2, T3, T4, R> func, T1 param1, T2 param2, T3 param3, T4 param4)
```

`value`为ture时，执行`func`

- 类型参数 `T1`：参数1类型
- 类型参数 `T2`：参数2类型
- 类型参数 `T3`：参数3类型
- 类型参数 `T4`：参数4类型
- 类型参数 `R`：返回值类型
- `func`：要执行的委托
- `param1`：委托参数1
- `param2`：委托参数2
- `param3`：委托参数3
- `param4`：委托参数4

**返回**：执行结果；`value`为false时，default值

#### `RunAsync`

```csharp
public Task? RunAsync(Func<Task> func)
```

`value`为ture时，执行`func`

- `func`：要执行的委托

**返回**：执行结果；`value`为false时，default值

#### `RunAsync`

```csharp
public Task<R>? RunAsync<R>(Func<Task<R>> func)
```

`value`为ture时，执行`func`

- 类型参数 `R`：返回值类型
- `func`：要执行的委托

**返回**：执行结果；`value`为false时，default值

#### `RunAsync`

```csharp
public Task? RunAsync<T1>(Func<T1, Task> func, T1 param1)
```

`value`为ture时，执行`func`

- 类型参数 `T1`：参数1类型
- `func`：要执行的委托
- `param1`：委托参数1

**返回**：执行结果；`value`为false时，default值

#### `RunAsync`

```csharp
public Task<R>? RunAsync<T1, R>(Func<T1, Task<R>> func, T1 param1)
```

`value`为ture时，执行`func`

- 类型参数 `T1`：参数1类型
- 类型参数 `R`：返回值类型
- `func`：要执行的委托
- `param1`：委托参数1

**返回**：执行结果；`value`为false时，default值

#### `RunAsync`

```csharp
public Task? RunAsync<T1, T2>(Func<T1, T2, Task> func, T1 param1, T2 param2)
```

`value`为ture时，执行`func`

- 类型参数 `T1`：参数1类型
- 类型参数 `T2`：参数2类型
- `func`：要执行的委托
- `param1`：委托参数1
- `param2`：委托参数2

**返回**：执行结果；`value`为false时，default值

#### `RunAsync`

```csharp
public Task<R>? RunAsync<T1, T2, R>(Func<T1, T2, Task<R>> func, T1 param1, T2 param2)
```

`value`为ture时，执行`func`

- 类型参数 `T1`：参数1类型
- 类型参数 `T2`：参数2类型
- 类型参数 `R`：返回值类型
- `func`：要执行的委托
- `param1`：委托参数1
- `param2`：委托参数2

**返回**：执行结果；`value`为false时，default值

#### `RunAsync`

```csharp
public Task? RunAsync<T1, T2, T3>(Func<T1, T2, T3, Task> func, T1 param1, T2 param2, T3 param3)
```

`value`为ture时，执行`func`

- 类型参数 `T1`：参数1类型
- 类型参数 `T2`：参数2类型
- 类型参数 `T3`：参数3类型
- `func`：要执行的委托
- `param1`：委托参数1
- `param2`：委托参数2
- `param3`：委托参数3

**返回**：执行结果；`value`为false时，default值

#### `RunAsync`

```csharp
public Task<R>? RunAsync<T1, T2, T3, R>(Func<T1, T2, T3, Task<R>> func, T1 param1, T2 param2, T3 param3)
```

`value`为ture时，执行`func`

- 类型参数 `T1`：参数1类型
- 类型参数 `T2`：参数2类型
- 类型参数 `T3`：参数3类型
- 类型参数 `R`：返回值类型
- `func`：要执行的委托
- `param1`：委托参数1
- `param2`：委托参数2
- `param3`：委托参数3

**返回**：执行结果；`value`为false时，default值

#### `RunAsync`

```csharp
public Task? RunAsync<T1, T2, T3, T4>(Func<T1, T2, T3, T4, Task> func, T1 param1, T2 param2, T3 param3, T4 param4)
```

`value`为ture时，执行`func`

- 类型参数 `T1`：参数1类型
- 类型参数 `T2`：参数2类型
- 类型参数 `T3`：参数3类型
- 类型参数 `T4`：参数4类型
- `func`：要执行的委托
- `param1`：委托参数1
- `param2`：委托参数2
- `param3`：委托参数3
- `param4`：委托参数4

**返回**：执行结果；`value`为false时，default值

#### `RunAsync`

```csharp
public Task<R>? RunAsync<T1, T2, T3, T4, R>(Func<T1, T2, T3, T4, Task<R>> func, T1 param1, T2 param2, T3 param3, T4 param4)
```

`value`为ture时，执行`func`

- 类型参数 `T1`：参数1类型
- 类型参数 `T2`：参数2类型
- 类型参数 `T3`：参数3类型
- 类型参数 `T4`：参数4类型
- 类型参数 `R`：返回值类型
- `func`：要执行的委托
- `param1`：委托参数1
- `param2`：委托参数2
- `param3`：委托参数3
- `param4`：委托参数4

**返回**：执行结果；`value`为false时，default值

---
