---
layout: default
title: RedisLockProvider
parent: Snail.Redis
ancestor: Snail.Redis
nav_order: 2
---

> 源码 `src/Snail.Redis/RedisLockProvider.cs` · 1 个公开类型 / 3 个公开成员 · [返回包目录](README.html)

---

## 类 `RedisLockProvider`

> 命名空间 `Snail.Redis` · 定义于第 12 行

```csharp
public sealed class RedisLockProvider : ILockProvider
```

Redis实现的锁提供程序

### 构造方法

| 名称 | 签名 | 说明 |
| --- | --- | --- |
| `RedisLockProvider` | `public RedisLockProvider(RedisManager manager)` | 构造方法 |

**`RedisLockProvider` 补充说明**

- `manager`

### 方法

#### `Lock`

```csharp
async Task<bool> ILockProvider.Lock(string key, string value, uint? maxTryCount, long? expireSeconds, IServerOptions server)
```

加锁

- `key`：加锁的Key；确保唯一
- `value`：锁的值；在释放锁时使用；只有值正确才能被释放掉
- `maxTryCount`：本次加锁尝试失败的最大重试次数；为null默认20次；每次重试间隔100ms。最大重试400次；为0则表示不尝试等待加锁，互斥锁
- `expireSeconds`：锁的过期时间（单位秒），防止死锁；<=0 则默认10分钟
- `server`：加锁服务器配置选项

**返回**：加锁成功返回true；否则返回false

#### `Unlock`

```csharp
Task<bool> ILockProvider.Unlock(string key, string value, IServerOptions server)
```

解锁

- `key`：加锁的Key
- `value`：锁的值；加锁时传入的锁值
- `server`：加锁服务器配置选项

**返回**：解锁成功返回true；否则返回false

---
