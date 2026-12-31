---
layout: default
title: InjectAttribute
parent: "Dependency / Attributes"
ancestor: Snail.Abstractions
nav_order: 3
---

> 源码 `src/Snail.Abstractions/Dependency/Attributes/InjectAttribute.cs` · 1 个公开类型 / 3 个公开成员 · [返回包目录](../../README.html)

---

## 类 `InjectAttribute`

> 命名空间 `Snail.Abstractions.Dependency.Attributes` · 定义于第 18 行

```csharp
public class InjectAttribute : Attribute, IInject
```

### 属性

| 名称 | 签名 | 说明 |
| --- | --- | --- |
| `Required` | `public bool Required { init; get; }` | 是否是必须的 为true时，若依赖注入构建值为空会报错 |
| `Key` | `public string? Key { init; get; }` | 依赖注入Key值，用于DI动态构建实例 1、用于区分同一个源（From）多个实现（to）的情况 2、默认行为：值为null；在【Constructor】和【Method】使用时忽略此属性 |

### 方法

#### `GetKey`

```csharp
string? IInject.GetKey(IDIManager manager) => Key
```

依赖注入Key值，用于DI动态构建实例

1、用于区分同一个源（From）多个实现（to）的情况

2、默认值为null

- `manager`

---
