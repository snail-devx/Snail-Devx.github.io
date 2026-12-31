---
layout: default
title: RunResult
parent: Common
ancestor: Snail.Utilities
nav_order: 11
---

> 源码 `src/Snail.Utilities/Common/RunResult.cs` · 2 个公开类型 / 19 个公开成员 · [返回包目录](../README.html)

---

## 类 `RunResult`

> 命名空间 `Snail.Utilities.Common` · 定义于第 6 行

```csharp
public class RunResult
```

运行结果信息

### 构造方法

| 名称 | 签名 | 说明 |
| --- | --- | --- |
| `RunResult` | `public RunResult(in bool success, in Exception? ex = null)` | 构造方法 |

**`RunResult` 补充说明**

- `success`：运行是否成功
- `ex`：运行过程中的异常信息对象

### 属性

| 名称 | 签名 | 说明 |
| --- | --- | --- |
| `Success` | `public bool Success { private init; get; }` | 运行是否成功 |
| `Exception` | `public Exception? Exception { private init; get; }` | 运行过程中的异常信息对象，一般在运行失败时传入 |

### 字段

| 名称 | 签名 | 说明 |
| --- | --- | --- |
| `SUCCESS` | `public static readonly RunResult SUCCESS = new RunResult(true)` | 运行成功 |
| `FAILED` | `public static readonly RunResult FAILED = new RunResult(false)` | 运行失败 |

### 运算符

| 名称 | 签名 | 说明 |
| --- | --- | --- |
| `RunResult(bool` | `public static implicit operator RunResult(bool success)` | 布尔转换成运行结果 |
| `RunResult(Exception` | `public static implicit operator RunResult(Exception ex)` | 异常转换成运行结果：运行失败，并记录异常对象 |
| `bool(RunResult` | `public static implicit operator bool(RunResult rt)` | RunResult转成Boolean，获取运行是否成功 |
| `Exception?(RunResult` | `public static implicit operator Exception?(RunResult rt)` | RunResult转成Exception，获取运行异常信息 |

**`RunResult(bool` 补充说明**

- `success`：是否成功

**`RunResult(Exception` 补充说明**

- `ex`：运行时的异常信息对象

**`bool(RunResult` 补充说明**

- `rt`

**`Exception?(RunResult` 补充说明**

- `rt`

---

## 类 `RunResult`

> 命名空间 `Snail.Utilities.Common` · 定义于第 78 行

```csharp
public sealed class RunResult<T> : RunResult
```

运行结果；支持泛型运行结果数据

- 类型参数 `T`：运行结果数据

### 构造方法

| 名称 | 签名 | 说明 |
| --- | --- | --- |
| `RunResult` | `public RunResult(in bool success, T? data = default, Exception? ex = null) : base(success, ex)` | 构造方法 |

**`RunResult` 补充说明**

- `success`：运行是否成功
- `ex`：运行过程中的异常信息对象
- `data`：结果结果数据

### 属性

| 名称 | 签名 | 说明 |
| --- | --- | --- |
| `Data` | `public T? Data { private init; get; }` | 结果结果数据 |

### 字段

| 名称 | 签名 | 说明 |
| --- | --- | --- |
| `SUCCESS` | `public static new readonly RunResult<T> SUCCESS = new RunResult<T>(true)` | 运行成功 |
| `FAILED` | `public static new readonly RunResult<T> FAILED = new RunResult<T>(false)` | 运行失败 |

### 运算符

| 名称 | 签名 | 说明 |
| --- | --- | --- |
| `RunResult<T>(bool` | `public static implicit operator RunResult<T>(bool success)` | 布尔转换成运行结果 |
| `RunResult<T>(Exception` | `public static implicit operator RunResult<T>(Exception ex)` | 异常转换成运行结果：运行失败，并记录异常对象 |
| `bool(RunResult<T>` | `public static implicit operator bool(RunResult<T> rt)` | RunResult转成Boolean，获取运行是否成功 |
| `Exception?(RunResult<T>` | `public static implicit operator Exception?(RunResult<T> rt)` | RunResult转成Exception，获取运行异常信息 |
| `T?(RunResult<T>` | `public static implicit operator T?(RunResult<T> rt)` | RunResult{T}转成运行返回结果 |
| `RunResult<T>(T?` | `public static implicit operator RunResult<T>(T? data)` | 运行返回值转成RunResult{T} |

**`RunResult<T>(bool` 补充说明**

- `success`：是否成功

**`RunResult<T>(Exception` 补充说明**

- `ex`：运行时的异常信息对象

**`bool(RunResult<T>` 补充说明**

- `rt`

**`Exception?(RunResult<T>` 补充说明**

- `rt`

**`T?(RunResult<T>` 补充说明**

- `rt`

**`RunResult<T>(T?` 补充说明**

- `data`：运行结果数据

---
