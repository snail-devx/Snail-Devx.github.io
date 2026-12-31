---
layout: default
title: Disposable
parent: Common
ancestor: Snail.Utilities
nav_order: 5
---

> 源码 `src/Snail.Utilities/Common/Disposable.cs` · 1 个公开类型 / 3 个公开成员 · [返回包目录](../README.html)

---

## 类 `Disposable`

> 命名空间 `Snail.Utilities.Common` · 定义于第 6 行

```csharp
public abstract class Disposable : IDisposable
```

可销毁对象

**说明 / 注意事项**

定义基类，方便复用，减少重复代码

### 属性

| 名称 | 签名 | 说明 |
| --- | --- | --- |
| `IsDisposed` | `protected bool IsDisposed { private set; get; }` | 是否已经释放过了 |

### 方法

#### `Dispose`

```csharp
protected virtual void Dispose(bool disposing)
```

对象释放

- `disposing`

#### `Dispose`

```csharp
void IDisposable.Dispose()
```

---
