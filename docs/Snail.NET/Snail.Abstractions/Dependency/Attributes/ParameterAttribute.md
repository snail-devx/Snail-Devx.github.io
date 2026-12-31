---
layout: default
title: ParameterAttribute
parent: "Dependency / Attributes"
ancestor: Snail.Abstractions
nav_order: 4
---

> 源码 `src/Snail.Abstractions/Dependency/Attributes/ParameterAttribute.cs` · 1 个公开类型 / 4 个公开成员 · [返回包目录](../../README.html)

---

## 类 `ParameterAttribute`

> 命名空间 `Snail.Abstractions.Dependency.Attributes` · 定义于第 12 行

```csharp
public class ParameterAttribute<T> : Attribute, IParameter
```

特性标签：【依赖注入】构建实例时的构造方法注入参数值

1、基于DI构建`T`类型参数值

2、仅在【属性、字段、方法参数】的标签上生效

- 类型参数 `T`：源类型

### 属性

| 名称 | 签名 | 说明 |
| --- | --- | --- |
| `Key` | `public string? Key { init; get; }` | `T`的依赖注入Key值，用于DI动态构建实例 |
| `Required` | `public bool Required { init; get; }` | 是否是必须的参数 为true时，若依赖注入构建值为空会报错 |
| `Name` | `public string? Name { init; get; }` | 参数名称：和`Type`配合使用，选举要传递信息的目标参数 1、Name为空时，则选举第一个类型为Type的参数 2、Name非空时，则选举类型为Type、且参数名为Name的参数 |

### 方法

#### `GetParameter`

```csharp
public object? GetParameter(in IDIManager manager)
```

获取参数值；由外部自己构建

---
