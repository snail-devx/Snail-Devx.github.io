---
layout: default
title: PoolableObject
parent: Common
ancestor: Snail.Utilities
nav_order: 9
---

> 源码 `src/Snail.Utilities/Common/PoolableObject.cs` · 2 个公开类型 / 5 个公开成员 · [返回包目录](../README.html)

---

## 类 `PoolableObject`

> 命名空间 `Snail.Utilities.Common` · 定义于第 10 行

```csharp
public abstract class PoolableObject : Disposable, IPoolable
```

可池化对象基类

1、对`IPoolable`做基础实现，简化复用

2、配合`ObjectPool{T}`使用，实现对象复用和自动回收

### 字段

| 名称 | 签名 | 说明 |
| --- | --- | --- |
| `IdleTime` | `protected DateTime IdleTime = DateTime.UtcNow` | 闲置时间 1、从什么时候开始闲置了；超过配置的闲置时间则自动回收 |

### 方法

#### `Dispose`

```csharp
protected override void Dispose(bool disposing)
```

对象释放

- `disposing`

---

## 类 `PoolableObject`

> 命名空间 `Snail.Utilities.Common` · 定义于第 55 行

```csharp
public class PoolableObject<T> : PoolableObject, IPoolable where T : notnull
```

可池化对象基类

1、包装`T`以支持的对象池中使用

2、配合`ObjectPool{T}`使用，实现对象复用和自动回收

- 类型参数 `T`：要代理放入对象池中的数据类型

### 构造方法

| 名称 | 签名 | 说明 |
| --- | --- | --- |
| `PoolableObject` | `public PoolableObject(T obj)` | 默认无参构造方法 |

### 字段

| 名称 | 签名 | 说明 |
| --- | --- | --- |
| `Object` | `public readonly T Object` | 对象实例 |

### 方法

#### `Dispose`

```csharp
protected override void Dispose(bool disposing)
```

销毁对象

- `disposing`

---
