---
layout: default
title: IParameter
parent: "Dependency / Interfaces"
ancestor: Snail.Abstractions
nav_order: 3
---

> 源码 `src/Snail.Abstractions/Dependency/Interfaces/IParameter.cs` · 2 个公开类型 / 1 个公开成员 · [返回包目录](../../README.html)

---

## 接口 `IParameter`

> 命名空间 `Snail.Abstractions.Dependency.Interfaces` · 定义于第 8 行

```csharp
public interface IParameter
```

接口约束：依赖注入的参数，在DI构建实例时，传递给实现类型的【构造方法】的参数

1、仅在【属性、字段、方法参数】的标签上生效，将标记的参数传递到对应实现类的构造方法中

2、自定义实现`GetParameter`方法；可基于`Resolve`动态构建值，也可固定值等等

---

## 接口 `IParameter`

> 命名空间 `Snail.Abstractions.Dependency.Interfaces` · 定义于第 36 行

```csharp
public interface IParameter<T> : IParameter
```

接口约束：依赖注入的参数，在DI构建实例时，传递给实现类型的【构造方法】的参数

1、仅在【属性、字段、方法参数】的标签上生效，将标记的参数传递到对应实现类的构造方法中

2、自定义实现`GetParameter`方法；可基于`Resolve`动态构建值，也可固定值等等

- 类型参数 `T`：参数类型

### 方法

#### `GetParameter`

```csharp
object? IParameter.GetParameter(in IDIManager manager)
```

获取参数值；由外部自己构建

- `manager`：DI管理器实例

---
