---
layout: default
title: ComponentAttribute
parent: "Dependency / Attributes"
ancestor: Snail.Abstractions
nav_order: 2
---

> 源码 `src/Snail.Abstractions/Dependency/Attributes/ComponentAttribute.cs` · 2 个公开类型 / 5 个公开成员 · [返回包目录](../../README.html)

---

## 类 `ComponentAttribute`

> 命名空间 `Snail.Abstractions.Dependency.Attributes` · 定义于第 11 行

```csharp
public class ComponentAttribute : Attribute, IComponent
```

特性标签：组件实现相关信息

1、用于程序启动时做自动扫描依赖注入，减少配置文件使用

2、支持Key值模式和工作空间模式

### 属性

| 名称 | 签名 | 说明 |
| --- | --- | --- |
| `Key` | `public string? Key { init; get; }` | 依赖注入Key值，用于DI动态构建实例 1、用于区分同一个源（From）多个实现（to）的情况 2、默认值为null |
| `From` | `public Type? From { init; get; }` | 源类型：当前组件实现哪个类型 1、为null时取自身作为From；不分析接口、基类等，如实现了IDisposable等系统接口，分析了占地方 |
| `Lifetime` | `public LifetimeType Lifetime { init; get; } = LifetimeType.Singleton` | 组件生命周期，默认【单例】 |

---

## 类 `ComponentAttribute`

> 命名空间 `Snail.Abstractions.Dependency.Attributes` · 定义于第 41 行

```csharp
public class ComponentAttribute<FromType> : Attribute, IComponent
```

特性标签：组件实现相关信息

1、用于程序启动时做自动扫描依赖注入，减少配置文件使用

2、支持Key值模式和工作空间模式

- 类型参数 `FromType`：依赖注入源类型

### 属性

| 名称 | 签名 | 说明 |
| --- | --- | --- |
| `Key` | `public string? Key { init; get; }` | 依赖注入Key值，用于DI动态构建实例 1、用于区分同一个源（From）多个实现（to）的情况 2、默认值为null |
| `Lifetime` | `public LifetimeType Lifetime { init; get; } = LifetimeType.Singleton` | 组件生命周期，默认【单例】 |

---
