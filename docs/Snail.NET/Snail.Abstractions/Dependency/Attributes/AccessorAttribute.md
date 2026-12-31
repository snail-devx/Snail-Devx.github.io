---
layout: default
title: AccessorAttribute
parent: "Dependency / Attributes"
ancestor: Snail.Abstractions
nav_order: 1
---

> 源码 `src/Snail.Abstractions/Dependency/Attributes/AccessorAttribute.cs` · 1 个公开类型 / 5 个公开成员 · [返回包目录](../../README.html)

---

## 类 `AccessorAttribute`

> 命名空间 `Snail.Abstractions.Dependency.Attributes` · 定义于第 18 行

```csharp
public class AccessorAttribute<IAccessor, IProvider> : Attribute, IInject, IParameter<IProvider>
```

特性标签：访问器依赖注入

1、用于依赖注入自动构建`IAccessor`实例

2、配置`IProvider`参数注入Key，动态构建实例作为`IAccessor`构造方法参数值传入

3、暂时不集成服务器地址配置选项参数注入

**说明 / 注意事项**

无实际意义

1、可通过`InjectAttribute`和`ParameterAttribute{Provider}`组装完成相同功能

2、方便Loging、Http、Message等这类访问器+提供程序架构模式，做依赖注入，在这里抽取的简化版注入标签

- 类型参数 `IAccessor`：访问器，如日志记录器，负责对外提供服务，内部调用日志提供程序完成日志记录
- 类型参数 `IProvider`：访问器提供程序，如日志提供程序负责具体日志记录

### 属性

| 名称 | 签名 | 说明 |
| --- | --- | --- |
| `Key` | `public string? Key { init; get; }` | `IAccessor`访问器依赖注入Key值 |
| `ProviderKey` | `public string? ProviderKey { init; get; }` | `IProvider`提供程序依赖注入key值 |
| `Required` | `public bool Required { init; get; }` | 是否是必须的 为true时，若依赖注入构建值为空会报错 |

### 方法

#### `GetKey`

```csharp
string? IInject.GetKey(IDIManager manager) => Key
```

依赖注入Key值，用于DI动态构建实例

1、用于区分同一个源（From）多个实现（to）的情况

2、默认值为null

- `manager`

#### `GetParameter`

```csharp
IProvider? IParameter<IProvider>.GetParameter(in IDIManager manager)
```

获取参数值；由外部自己构建

- `manager`：DI管理器实例

---
