---
layout: default
title: LockSlimExtension
parent: "Threading / Extensions"
ancestor: Snail.Utilities
nav_order: 2
---

> 源码 `src/Snail.Utilities/Threading/Extensions/LockSlimExtension.cs` · 1 个公开类型 / 19 个公开成员 · [返回包目录](../../README.html)

---

## 类 `LockSlimExtension`

> 命名空间 `Snail.Utilities.Threading.Extensions` · 定义于第 5 行

```csharp
public static class LockSlimExtension
```

读写锁扩展

### 方法

#### `RunInRead`

```csharp
public static void RunInRead(this ReaderWriterLockSlim lockSlim, in Action action)
```

在“读锁”环境下运行委托

1、使用场景：所有action操作都是读；多线程并发读取

- `lockSlim`：读写锁
- `action`：要执行的动作

#### `RunInRead`

```csharp
public static void RunInRead<T>(this ReaderWriterLockSlim lockSlim, in Action<T> action, in T param1)
```

在“读锁”环境下运行委托

1、使用场景：所有action操作都是读；多线程并发读取

2、action可带一个参数，简化方法执行操作，不用专门启一个无参数动作()=>{}

- 类型参数 `T`
- `lockSlim`：读写锁
- `action`：要执行的动作
- `param1`：`action`的第一个参数

#### `RunInRead`

```csharp
public static void RunInRead<T1, T2>(this ReaderWriterLockSlim lockSlim, in Action<T1, T2> action, in T1 param1, in T2 param2)
```

在“读锁”环境下运行委

1、使用场景：所有action操作都是读；多线程并发读取

2、action可带两个参数，简化方法执行操作，不用专门启一个无参数动作()=>{}

- 类型参数 `T1`
- 类型参数 `T2`
- `lockSlim`：读写锁
- `action`：要执行的动作
- `param1`：`action`的第一个参数
- `param2`：`action`的第二个参数

#### `RunInRead`

```csharp
public static TResult RunInRead<TResult>(this ReaderWriterLockSlim lockSlim, in Func<TResult> func)
```

在“读锁”环境下运行委托

1、使用场景：所有action操作都是读，但有返回值；多线程并发读取

- 类型参数 `TResult`
- `lockSlim`：读写锁
- `func`：要执行的动作

#### `RunInRead`

```csharp
public static TResult RunInRead<T1, TResult>(this ReaderWriterLockSlim lockSlim, in Func<T1, TResult> func, in T1 param1)
```

在“读锁”环境下运行委

1、使用场景：所有action操作都是读，但有返回值；多线程并发读取

2、action可带一个参数，简化方法执行操作，不用专门启一个无参数动作()=>{}

- 类型参数 `T1`
- 类型参数 `TResult`
- `lockSlim`：读写锁
- `func`：要执行的动作
- `param1`：`func`的第一个参数

#### `RunInRead`

```csharp
public static TResult RunInRead<T1, T2, TResult>(this ReaderWriterLockSlim lockSlim, in Func<T1, T2, TResult> func, in T1 param1, in T2 param2)
```

在“读锁”环境下运行委托

1、使用场景：所有action操作都是读，但有返回值；多线程并发读取

2、action可带两个参数，简化方法执行操作，不用专门启一个无参数动作()=>{}

- 类型参数 `T1`
- 类型参数 `T2`
- 类型参数 `TResult`
- `lockSlim`：读写锁
- `func`：要执行的动作
- `param1`：`func`的第一个参数
- `param2`：`func`的第二个参数

#### `RunInWrite`

```csharp
public static void RunInWrite(this ReaderWriterLockSlim lockSlim, in Action action)
```

在“写锁”环境下运行委托

1、使用场景：所有action操作都是写；多线程并发读取

- `lockSlim`：读写锁
- `action`：要执行的动作

#### `RunInWrite`

```csharp
public static void RunInWrite<T>(this ReaderWriterLockSlim lockSlim, in Action<T> action, in T param1)
```

在“写锁”环境下运行委

1、使用场景：所有action操作都是写；多线程并发读取

2、action可带一个参数，简化方法执行操作，不用专门启一个无参数动作()=>{}

- 类型参数 `T`
- `lockSlim`：读写锁
- `action`：要执行的动作
- `param1`：`action`的第一个参数

#### `RunInWrite`

```csharp
public static void RunInWrite<T1, T2>(this ReaderWriterLockSlim lockSlim, in Action<T1, T2> action, in T1 param1, in T2 param2)
```

在“写锁”环境下运行委托

1、使用场景：所有action操作都是写；多线程并发读取

2、action可带两个参数，简化方法执行操作，不用专门启一个无参数动作()=>{}

- 类型参数 `T1`
- 类型参数 `T2`
- `lockSlim`：读写锁
- `action`：要执行的动作
- `param1`：`action`的第一个参数
- `param2`：`action`的第二个参数

#### `RunInWrite`

```csharp
public static TResult RunInWrite<TResult>(this ReaderWriterLockSlim lockSlim, in Func<TResult> func)
```

在“写锁”环境下运行委托

1、使用场景：所有action操作都是写，但有返回值；多线程并发读取

- 类型参数 `TResult`
- `lockSlim`：读写锁
- `func`：要执行的动作

#### `RunInWrite`

```csharp
public static TResult RunInWrite<T1, TResult>(this ReaderWriterLockSlim lockSlim, in Func<T1, TResult> func, in T1 param1)
```

在“写锁”环境下运行委托

1、使用场景：所有action操作都是写，但有返回值；多线程并发读取

2、action可带一个参数，简化方法执行操作，不用专门启一个无参数动作()=>{}

- 类型参数 `T1`
- 类型参数 `TResult`
- `lockSlim`：读写锁
- `func`：要执行的动作
- `param1`：`func`的第一个参数

#### `RunInWrite`

```csharp
public static TResult RunInWrite<T1, T2, TResult>(this ReaderWriterLockSlim lockSlim, in Func<T1, T2, TResult> func, in T1 param1, in T2 param2)
```

在“写锁”环境下运行委托

1、使用场景：所有action操作都是写，但有返回值；多线程并发读取

2、action可带两个参数，简化方法执行操作，不用专门启一个无参数动作()=>{}

- 类型参数 `T1`
- 类型参数 `T2`
- 类型参数 `TResult`
- `lockSlim`：读写锁
- `func`：要执行的动作
- `param1`：`func`的第一个参数
- `param2`：`func`的第二个参数

#### `RunInUpgrade`

```csharp
public static void RunInUpgrade(this ReaderWriterLockSlim lockSlim, in Action action)
```

在“可升级为写锁”环境下运行委托

1、使用场景：action操作默认读，可再升级为写锁；多线程并发读取

- `lockSlim`：读写锁
- `action`：要执行的动作

#### `RunInUpgrade`

```csharp
public static void RunInUpgrade<T>(this ReaderWriterLockSlim lockSlim, in Action<T> action, in T param1)
```

在“可升级为写锁”环境下运行委托

1、使用场景：action操作默认读，可再升级为写锁；多线程并发读取

2、action可带一个参数，简化方法执行操作，不用专门启一个无参数动作()=>{}

- 类型参数 `T`
- `lockSlim`：读写锁
- `action`：要执行的动作
- `param1`：`action`的第一个参数

#### `RunInUpgrade`

```csharp
public static void RunInUpgrade<T1, T2>(this ReaderWriterLockSlim lockSlim, in Action<T1, T2> action, in T1 param1, in T2 param2)
```

在“可升级为写锁”环境下运行委托

1、使用场景：action操作默认读，可再升级为写锁；多线程并发读取

2、action可带两个参数，简化方法执行操作，不用专门启一个无参数动作()=>{}

- 类型参数 `T1`
- 类型参数 `T2`
- `lockSlim`：读写锁
- `action`：要执行的动作
- `param1`：`action`的第一个参数
- `param2`：`action`的第二个参数

#### `RunInUpgrade`

```csharp
public static void RunInUpgrade<T1, T2, T3>(this ReaderWriterLockSlim lockSlim, in Action<T1, T2, T3> action, in T1 param1, in T2 param2, in T3 param3)
```

在“可升级为写锁”环境下运行委

1、使用场景：action操作默认读，可再升级为写锁；多线程并发读取

2、action可带三个参数，简化方法执行操作，不用专门启一个无参数动作()=>{}

- 类型参数 `T1`
- 类型参数 `T2`
- 类型参数 `T3`
- `lockSlim`：读写锁
- `action`：要执行的动作
- `param1`：`action`的第一个参数
- `param2`：`action`的第二个参数
- `param3`：`action`的第三个参数

#### `RunInUpgrade`

```csharp
public static TResult RunInUpgrade<TResult>(this ReaderWriterLockSlim lockSlim, in Func<TResult> func)
```

在“可升级为写锁”环境下运行委托

1、使用场景：action操作默认读，可再升级为写锁，但有返回值；多线程并发读取

- 类型参数 `TResult`
- `lockSlim`：读写锁
- `func`：要执行的动作

#### `RunInUpgrade`

```csharp
public static TResult RunInUpgrade<T1, TResult>(this ReaderWriterLockSlim lockSlim, in Func<T1, TResult> func, in T1 param1)
```

在“可升级为写锁”环境下运行委托

1、使用场景：action操作默认读，可再升级为写锁，但有返回值；多线程并发读取

2、action可带一个参数，简化方法执行操作，不用专门启一个无参数动作()=>{}

- 类型参数 `T1`
- 类型参数 `TResult`
- `lockSlim`：读写锁
- `func`：要执行的动作
- `param1`：`func`的第一个参数

#### `RunInUpgrade`

```csharp
public static TResult RunInUpgrade<T1, T2, TResult>(this ReaderWriterLockSlim lockSlim, in Func<T1, T2, TResult> func, in T1 param1, in T2 param2)
```

在“可升级为写锁”环境下运行委托

1、使用场景：action操作默认读，可再升级为写锁，但有返回值；多线程并发读取

2、action可带两个参数，简化方法执行操作，不用专门启一个无参数动作()=>{}

- 类型参数 `T1`
- 类型参数 `T2`
- 类型参数 `TResult`
- `lockSlim`：读写锁
- `func`：要执行的动作
- `param1`：`func`的第一个参数
- `param2`：`func`的第二个参数

---
