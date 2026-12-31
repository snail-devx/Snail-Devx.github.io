---
layout: default
title: LockerExtensions
parent: "Distribution / Extensions"
ancestor: Snail.Abstractions
nav_order: 2
---

> 源码 `src/Snail.Abstractions/Distribution/Extensions/LockerExtensions.cs` · 1 个公开类型 / 8 个公开成员 · [返回包目录](../../README.html)

---

## 类 `LockerExtensions`

> 命名空间 `Snail.Abstractions.Distribution.Extensions` · 定义于第 10 行

```csharp
public static class LockerExtensions
```

`ILocker`扩展方法

### 方法

#### `TryLock`

```csharp
public static async Task<RunResult> TryLock(this ILocker locker, string key, string value, uint maxTryCount = 20, int expireSeconds = 60)
```

尝试加锁；拦截加锁异常

- `locker`：加锁器
- `key`：加锁的Key；确保唯一
- `value`：锁的值；在释放锁时使用；只有值正确才能被释放掉
- `maxTryCount`：本次加锁尝试失败的最大重试次数；为null默认20次；每次重试间隔100ms。最大重试400次；为0则表示不尝试等待加锁，互斥锁
- `expireSeconds`：锁的过期时间（单位秒），防止死锁；<=0 则默认10分钟

**返回**：运行结果；若为加锁失败，则`Exception`为`LockException`

#### `TryUnlock`

```csharp
public static async Task<RunResult> TryUnlock(this ILocker locker, string key, string value)
```

尝试解锁；拦截解锁异常

- `locker`：加锁器
- `key`：加锁的Key
- `value`：锁的值；加锁时传入的锁值

**返回**：运行结果；若为解锁失败，则`Exception`为`LockException`

#### `Run`

```csharp
public static async Task<RunResult> Run(this ILocker locker, string key, string value, Action action, uint maxTryCount = 20, int expireSeconds = 60)
```

加锁运行委托

- `locker`：加锁器
- `key`：加锁Key
- `value`：加锁值
- `action`：执行委托
- `maxTryCount`：本次加锁尝试失败的最大重试次数；每次重试间隔100ms。最大重试400次；为0则表示不尝试等待加锁，互斥所
- `expireSeconds`：锁的过期时间（单位秒），防止死锁；<=0 则默认10分钟

**返回**：运行结果；若为加锁失败，则`Exception`为`LockException`

#### `Run`

```csharp
public static async Task<RunResult> Run(this ILocker locker, string key, string value, Func<Task> func, uint maxTryCount = 20, int expireSeconds = 60)
```

加锁运行委托

- `locker`：加锁器
- `key`：加锁Key
- `value`：加锁值
- `func`：执行委托
- `maxTryCount`：本次加锁尝试失败的最大重试次数；每次重试间隔100ms。最大重试400次；为0则表示不尝试等待加锁，互斥所
- `expireSeconds`：锁的过期时间（单位秒），防止死锁；<=0 则默认10分钟

**返回**：运行结果；若为加锁失败，则`Exception`为`LockException`

#### `Run`

```csharp
public static async Task<RunResult<T>> Run<T>(this ILocker locker, string key, string value, Func<T> func, uint maxTryCount = 20, int expireSeconds = 60)
```

加锁运行委托

- `locker`：加锁器
- `key`：加锁Key
- `value`：加锁值
- `func`：执行委托
- `maxTryCount`：本次加锁尝试失败的最大重试次数；每次重试间隔100ms。最大重试400次；为0则表示不尝试等待加锁，互斥所
- `expireSeconds`：锁的过期时间（单位秒），防止死锁；<=0 则默认10分钟

**返回**：运行结果；若为加锁失败，则`Exception`为`LockException`

#### `Run`

```csharp
public static async Task<RunResult<T>> Run<T>(this ILocker locker, string key, string value, Func<Task<T>> func, uint maxTryCount = 20, int expireSeconds = 60)
```

加锁运行委托

- `locker`：加锁器
- `key`：加锁Key
- `value`：加锁值
- `func`：执行委托
- `maxTryCount`：本次加锁尝试失败的最大重试次数；每次重试间隔100ms。最大重试400次；为0则表示不尝试等待加锁，互斥所
- `expireSeconds`：锁的过期时间（单位秒），防止死锁；<=0 则默认10分钟

**返回**：运行结果；若为加锁失败，则`Exception`为`LockException`

#### `RunSync`

```csharp
public static RunResult RunSync(this ILocker locker, string key, string value, Action action, uint maxTryCount = 20, int expireSeconds = 60)
```

加锁运行委托

- `locker`：加锁器
- `key`：加锁Key
- `value`：加锁值
- `action`：执行委托
- `maxTryCount`：本次加锁尝试失败的最大重试次数；每次重试间隔100ms。最大重试400次；为0则表示不尝试等待加锁，互斥所
- `expireSeconds`：锁的过期时间（单位秒），防止死锁；<=0 则默认10分钟

**返回**：运行结果；若为加锁失败，则`Exception`为`LockException`

#### `RunSync`

```csharp
public static RunResult<T> RunSync<T>(this ILocker locker, string key, string value, Func<T> func, uint maxTryCount = 20, int expireSeconds = 60)
```

加锁运行委托

- `locker`：加锁器
- `key`：加锁Key
- `value`：加锁值
- `func`：执行委托
- `maxTryCount`：本次加锁尝试失败的最大重试次数；每次重试间隔100ms。最大重试400次；为0则表示不尝试等待加锁，互斥所
- `expireSeconds`：锁的过期时间（单位秒），防止死锁；<=0 则默认10分钟

**返回**：运行结果；若为加锁失败，则`Exception`为`LockException`

---
