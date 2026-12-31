---
layout: default
title: ApplicationExtensions
parent: "Dependency / Extensions"
ancestor: Snail.Abstractions
nav_order: 1
---

> 源码 `src/Snail.Abstractions/Dependency/Extensions/ApplicationExtensions.cs` · 1 个公开类型 / 2 个公开成员 · [返回包目录](../../README.html)

---

## 类 `ApplicationExtensions`

> 命名空间 `Snail.Abstractions.Dependency.Extensions` · 定义于第 10 行

```csharp
public static class ApplicationExtensions
```

`Dependency`针对`IApplication`的扩展方法

### 方法

#### `Resolve`

```csharp
public T? Resolve<T>(string? key = null, IParameter[]? parameters = null)
```

使用【依赖注入根服务】构建泛型实例

1、通过`Services`进行泛型实例构建

- 类型参数 `T`：依赖注入源类型
- `key`：依赖注入Key值，用于DI动态构建实例
- `parameters`：实现类型的构造方法执行时注入的参数信息

#### `ResolveRequired`

```csharp
public T ResolveRequired<T>(string? key = null, IParameter[]? parameters = null)
```

使用【依赖注入根服务】构建有效泛型实例，返回null报错

1、通过`Services`进行泛型实例构建

- 类型参数 `T`：依赖注入源类型
- `key`：依赖注入Key值，用于DI动态构建实例
- `parameters`：实现类型的构造方法执行时注入的参数信息

---
