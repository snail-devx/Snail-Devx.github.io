---
layout: default
title: Locker
parent: Distribution
ancestor: Snail
nav_order: 3
---

> 源码 `src/Snail/Distribution/Locker.cs` · 1 个公开类型 / 3 个公开成员 · [返回包目录](../README.html)

---

## 类 `Locker`

> 命名空间 `Snail.Distribution` · 定义于第 11 行

```csharp
public sealed class Locker : ILocker
```

分布式锁

### 构造方法

| 名称 | 签名 | 说明 |
| --- | --- | --- |
| `Locker` | `public Locker(IServerOptions server, ILockProvider? provider)` | 构造方法 |

**`Locker` 补充说明**

- `server`：缓存服务器配置选项
- `provider`：缓存提供程序，用于实际读写缓存

### 方法

#### `Lock`

```csharp
Task<bool> ILocker.Lock(string key, string value, uint maxTryCount, int expireSeconds)
```

加锁

- `key`：加锁的Key；确保唯一
- `value`：锁的值；在释放锁时使用；只有值正确才能被释放掉
- `maxTryCount`：本次加锁尝试失败的最大重试次数；每次重试间隔100ms。最大重试400次；为0则表示不尝试等待加锁，互斥所
- `expireSeconds`：锁的过期时间（单位秒），防止死锁；<=0 则默认10分钟

**返回**：加锁成功返回true；否则返回false

#### `Unlock`

```csharp
Task<bool> ILocker.Unlock(string key, string value)
```

解锁

- `key`：加锁的Key
- `value`：锁的值；加锁时传入的锁值

**返回**：解锁成功返回true；否则返回false

---
