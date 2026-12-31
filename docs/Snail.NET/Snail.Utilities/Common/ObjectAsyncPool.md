---
layout: default
title: ObjectAsyncPool
parent: Common
ancestor: Snail.Utilities
nav_order: 6
---

> 源码 `src/Snail.Utilities/Common/ObjectAsyncPool.cs` · 1 个公开类型 / 10 个公开成员 · [返回包目录](../README.html)

---

## 类 `ObjectAsyncPool`

> 命名空间 `Snail.Utilities.Common` · 定义于第 13 行

```csharp
public sealed class ObjectAsyncPool<T> : Disposable where T : class, IPoolable
```

对象异步池：管理对象的构建，回收

1、对象的复用条件支持异步断言

2、对象的创建支持异步

**说明 / 注意事项**

和`ObjectPool{T}`功能相似，加锁机制不通用

### 构造方法

| 名称 | 签名 | 说明 |
| --- | --- | --- |
| `ObjectAsyncPool` | `public ObjectAsyncPool(TimeSpan idleInterval)` | 构造方法 |

**`ObjectAsyncPool` 补充说明**

- `idleInterval`：闲置时间间隔：超过此间隔时间的闲置对象自动回收掉

### 属性

| 名称 | 签名 | 说明 |
| --- | --- | --- |
| `Count` | `public int Count => _items.Count` | 对象数量 |

### 字段

| 名称 | 签名 | 说明 |
| --- | --- | --- |
| `IdleInterval` | `public readonly TimeSpan IdleInterval` | 闲置时间间隔：超过此间隔时间的闲置对象自动回收掉 |

### 方法

#### `GetOrAdd`

```csharp
public T GetOrAdd(Func<T> addFunc)
```

获取空闲对象，无则创建新的

- `addFunc`：创建新对象的委托方法

**返回**：空闲对象，自动执行`Using`，标记为using状态；使用完成后执行`Used`方法

#### `GetOrAdd`

```csharp
public T GetOrAdd(Func<T, bool>? predicate, Func<T> addFunc, bool autoUsing = true)
```

获取符合条件对象，无则创建新的

- `predicate`：为null则获取空闲对象
- `addFunc`：创建新对象的委托方法
- `autoUsing`：是否自动执行`Using`方法，将对象标记为使用状态；推荐true，外部手动using，需要做好并发管理

**返回**：空闲对象；使用完成后执行`Used`方法

#### `GetOrAdd`

```csharp
public Task<T> GetOrAdd(Func<Task<T>> addFunc)
```

获取空闲对象，无则创建新的

- `addFunc`：创建新对象的委托方法

**返回**：空闲对象，自动执行`Using`，标记为using状态；使用完成后执行`Used`方法

#### `GetOrAdd`

```csharp
public async Task<T> GetOrAdd(Func<T, bool>? predicate, Func<Task<T>> addFunc, bool autoUsing = true)
```

获取符合条件对象，无则创建新的

- `predicate`：为null则获取空闲对象
- `addFunc`：创建新对象的委托方法
- `autoUsing`：是否自动执行`Using`方法，将对象标记为使用状态；推荐true，外部手动using，需要做好并发管理

**返回**：空闲对象；使用完成后执行`Used`方法

#### `GetOrAdd`

```csharp
public async Task<T> GetOrAdd(Func<T, Task<bool>> predicate, Func<T> addFunc, bool autoUsing = true)
```

获取符合条件对象，无则创建新的

- `predicate`：为null则获取空闲对象
- `addFunc`：创建新对象的委托方法
- `autoUsing`：是否自动执行`Using`方法，将对象标记为使用状态；推荐true，外部手动using，需要做好并发管理

**返回**：空闲对象；使用完成后执行`Used`方法

#### `GetOrAdd`

```csharp
public async Task<T> GetOrAdd(Func<T, Task<bool>>? predicate, Func<Task<T>> addFunc, bool autoUsing = true)
```

获取符合条件对象，无则创建新的

- `predicate`：为null则获取空闲对象
- `addFunc`：创建新对象的委托方法
- `autoUsing`：是否自动执行`Using`方法，将对象标记为使用状态；推荐true，外部手动using，需要做好并发管理

**返回**：空闲对象；使用完成后执行`Used`方法

#### `Dispose`

```csharp
protected override void Dispose(bool disposing)
```

对象释放

- `disposing`

---
