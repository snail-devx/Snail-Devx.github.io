---
layout: default
title: LockException
parent: "Distribution / Exceptions"
ancestor: Snail.Abstractions
nav_order: 1
---

> 源码 `src/Snail.Abstractions/Distribution/Exceptions/LockException.cs` · 1 个公开类型 / 3 个公开成员 · [返回包目录](../../README.html)

---

## 类 `LockException`

> 命名空间 `Snail.Abstractions.Distribution.Exceptions` · 定义于第 6 行

```csharp
public sealed class LockException : Exception
```

锁操作异常

### 构造方法

| 名称 | 签名 | 说明 |
| --- | --- | --- |
| `LockException` | `public LockException(string key, string value, Exception? innerException = null) : base($"锁操作失败：key={key};value={value}", innerException)` | 构造方法 |

**`LockException` 补充说明**

- `key`
- `value`
- `innerException`

### 属性

| 名称 | 签名 | 说明 |
| --- | --- | --- |
| `Key` | `public string Key { private init; get; }` | 加锁Key值 |
| `Value` | `public string Value { private init; get; }` | 加锁值 |

---
