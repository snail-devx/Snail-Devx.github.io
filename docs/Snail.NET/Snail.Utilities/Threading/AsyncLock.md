---
layout: default
title: AsyncLock
parent: Threading
ancestor: Snail.Utilities
nav_order: 2
---

> 源码 `src/Snail.Utilities/Threading/AsyncLock.cs` · 2 个公开类型 / 4 个公开成员 · [返回包目录](../README.html)

---

## 类 `AsyncLock`

> 命名空间 `Snail.Utilities.Threading` · 定义于第 5 行

```csharp
public sealed class AsyncLock
```

异步锁；用于“代码块中存在await异步方法调用时”的并发控制

### 方法

#### `Wait`

```csharp
public LockScope Wait()
```

同步等待进入锁作用域

**说明 / 注意事项**

外部请使用using进行锁自动释放

#### `Await`

```csharp
public async Task<LockScope> Await()
```

异步等待进入锁作用域；用于async方法中控制并发

**说明 / 注意事项**

外部请使用using进行锁自动释放

---

## 类 `AsyncLock.LockScope`

> 命名空间 `Snail.Utilities.Threading` · 定义于第 54 行

```csharp
public class LockScope : IDisposable
```

锁的作用域

### 事件

| 名称 | 签名 | 说明 |
| --- | --- | --- |
| `OnDestroy` | `public event Action? OnDestroy` | 事件：销毁时 |

### 方法

#### `Dispose`

```csharp
void IDisposable.Dispose()
```

销毁

---
