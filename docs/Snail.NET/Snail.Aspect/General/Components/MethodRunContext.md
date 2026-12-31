---
layout: default
title: MethodRunContext
parent: "General / Components"
ancestor: Snail.Aspect
nav_order: 1
---

> 源码 `src/Snail.Aspect/General/Components/MethodRunContext.cs` · 1 个公开类型 / 4 个公开成员 · [返回包目录](../../README.html)

---

## 类 `MethodRunContext`

> 命名空间 `Snail.Aspect.General.Components` · 定义于第 12 行

```csharp
public sealed class MethodRunContext
```

方法执行时的上下文；实现方法执行拦截，切面注入逻辑

1、配合`IMethodInterceptor`使用

2、记录方法名称、参数等信息

3、存储、修改方法返回值数据

### 构造方法

| 名称 | 签名 | 说明 |
| --- | --- | --- |
| `MethodRunContext` | `public MethodRunContext(string method, IDictionary<string, object?>? parameters)` | 构造方法 |

**`MethodRunContext` 补充说明**

- `method`
- `parameters`

### 属性

| 名称 | 签名 | 说明 |
| --- | --- | --- |
| `ReturnValue` | `public object? ReturnValue { set; get; }` | 执行方法的返回值；若方法为void或者Task，则无返回值 |

### 字段

| 名称 | 签名 | 说明 |
| --- | --- | --- |
| `Method` | `public readonly string Method` | 执行的方法名称 |
| `Parameters` | `public readonly IDictionary<string, object?>? Parameters` | 方法传入的参数 |

---
