---
layout: default
title: ObjectExtensions
parent: "Threading / Extensions"
ancestor: Snail.Utilities
nav_order: 3
---

> 源码 `src/Snail.Utilities/Threading/Extensions/ObjectExtensions.cs` · 1 个公开类型 / 6 个公开成员 · [返回包目录](../../README.html)

---

## 类 `ObjectExtensions`

> 命名空间 `Snail.Utilities.Threading.Extensions` · 定义于第 6 行

```csharp
public static class ObjectExtensions
```

`object`针对多线程的扩展

### 方法

#### `TryLock`

```csharp
public static T? TryLock<T>(this object obj, Func<bool> predicate, Func<T> lockFunc)
```

断言条件为true时，对obj进行加锁

- 类型参数 `T`：加锁后执行`lockFunc`的返回值
- `obj`：要加锁的对象
- `predicate`：加锁断言条件，满足时才加锁
- `lockFunc`：加锁成功后执行的Func

#### `TryLock`

```csharp
public static T? TryLock<P1, T>(this object obj, Func<bool> predicate, Func<P1, T> lockFunc, P1 p1)
```

断言条件为true时，对obj进行加锁

- 类型参数 `P1`：加锁后执行`lockFunc`的参数1类型
- 类型参数 `T`：加锁后执行`lockFunc`的返回值
- `obj`：要加锁的对象
- `predicate`：加锁断言条件，满足时才加锁
- `lockFunc`：加锁成功后执行的Func
- `p1`：加锁成功后执行`lockFunc`，传递的参数`p1`

#### `TryLock`

```csharp
public static T? TryLock<P1, P2, T>(this object obj, Func<bool> predicate, Func<P1, P2, T> lockFunc, P1 p1, P2 p2)
```

断言条件为true时，对obj进行加锁

- 类型参数 `P1`：加锁后执行`lockFunc`的参数1类型
- 类型参数 `P2`：加锁后执行`lockFunc`的参数2类型
- 类型参数 `T`：加锁后执行`lockFunc`的返回值
- `obj`：要加锁的对象
- `predicate`：加锁断言条件，满足时才加锁
- `lockFunc`：加锁成功后执行的Func
- `p1`：加锁成功后执行`lockFunc`，传递的参数`p1`
- `p2`：加锁成功后执行`lockFunc`，传递的参数`p1`

#### `TryLock`

```csharp
public static void TryLock(this object obj, Func<bool> predicate, Action lockAction)
```

断言条件为true时，对obj进行加锁

- `obj`：要加锁的对象
- `predicate`：加锁断言条件，满足时才加锁
- `lockAction`：加锁成功后执行的Func

#### `TryLock`

```csharp
public static void TryLock<P1>(this object obj, Func<bool> predicate, Action<P1> lockAction, P1 p1)
```

断言条件为true时，对obj进行加锁

- 类型参数 `P1`：加锁后执行`lockAction`的参数1类型
- `obj`：要加锁的对象
- `predicate`：加锁断言条件，满足时才加锁
- `lockAction`：加锁成功后执行的Func
- `p1`：加锁成功后执行`lockAction`，传递的参数`p1`

#### `TryLock`

```csharp
public static void TryLock<P1, P2>(this object obj, Func<bool> predicate, Action<P1, P2> lockAction, P1 p1, P2 p2)
```

断言条件为true时，对obj进行加锁

- 类型参数 `P1`：加锁后执行`lockAction`的参数1类型
- 类型参数 `P2`：加锁后执行`lockAction`的参数2类型
- `obj`：要加锁的对象
- `predicate`：加锁断言条件，满足时才加锁
- `lockAction`：加锁成功后执行的Func
- `p1`：加锁成功后执行`lockAction`，传递的参数`p1`
- `p2`：加锁成功后执行`lockAction`，传递的参数`p1`

---
