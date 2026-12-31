---
layout: default
title: StringParameterAttribute
parent: "Dependency / Attributes"
ancestor: Snail.Abstractions
nav_order: 5
---

> 源码 `src/Snail.Abstractions/Dependency/Attributes/StringParameterAttribute.cs` · 1 个公开类型 / 3 个公开成员 · [返回包目录](../../README.html)

---

## 类 `StringParameterAttribute`

> 命名空间 `Snail.Abstractions.Dependency.Attributes` · 定义于第 10 行

```csharp
public sealed class StringParameterAttribute : Attribute, IParameter<string>
```

特性标签：【依赖注入】构建实例时的构造方法注入的`string`类型参数值

1、仅在【属性、字段、方法参数】的标签上生效

### 属性

| 名称 | 签名 | 说明 |
| --- | --- | --- |
| `Value` | `public string? Value { init; get; }` | 字符串参数值 |
| `Name` | `public string? Name { init; get; }` | 参数名称：和`Type`配合使用，选举要传递信息的目标参数 1、Name为空时，则选举第一个类型为Type的参数 2、Name非空时，则选举类型为Type、且参数名为Name的参数 |

### 方法

#### `GetParameter`

```csharp
string? IParameter<string>.GetParameter(in IDIManager manager) => Value
```

获取参数值；由外部自己构建

- `manager`：DI管理器实例

---
