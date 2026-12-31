---
layout: default
title: Parameter
parent: "Dependency / DataModels"
ancestor: Snail.Abstractions
nav_order: 2
---

> 源码 `src/Snail.Abstractions/Dependency/DataModels/Parameter.cs` · 1 个公开类型 / 5 个公开成员 · [返回包目录](../../README.html)

---

## 类 `Parameter`

> 命名空间 `Snail.Abstractions.Dependency.DataModels` · 定义于第 9 行

```csharp
public class Parameter<T> : IParameter<T>
```

依赖注入参数对象

- 类型参数 `T`

### 构造方法

| 名称 | 签名 | 说明 |
| --- | --- | --- |
| `Parameter` | `public Parameter(T value) : this(name: null, value) { }` | 构造方法 name使用null |
| `Parameter` | `public Parameter(string? name, T value)` | 构造方法 |

**`Parameter` 补充说明**

- `value`：参数值

**`Parameter` 补充说明**

- `name`：参数名
- `value`：参数值

### 字段

| 名称 | 签名 | 说明 |
| --- | --- | --- |
| `Name` | `public readonly string? Name` | 参数名 |
| `Value` | `public readonly T Value` | 参数值 |

### 方法

#### `GetParameter`

```csharp
T? IParameter<T>.GetParameter(in IDIManager manager) => Value
```

取参数值

- `manager`

---
