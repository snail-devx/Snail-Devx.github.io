---
layout: default
title: CustomAttributeExtensions
parent: "Dependency / Extensions"
ancestor: Snail.Abstractions
nav_order: 2
---

> 源码 `src/Snail.Abstractions/Dependency/Extensions/CustomAttributeExtensions.cs` · 1 个公开类型 / 5 个公开成员 · [返回包目录](../../README.html)

---

## 类 `CustomAttributeExtensions`

> 命名空间 `Snail.Abstractions.Dependency.Extensions` · 定义于第 11 行

```csharp
public static class CustomAttributeExtensions
```

依赖注入针对`ICustomAttributeProvider`的扩展方法

### 方法

#### `HasInjectAttribute`

```csharp
public static bool HasInjectAttribute(this ICustomAttributeProvider provider, out IInject? inject)
```

是否有实现`IInject`接口的特性标签

1、内部判断传入type的GetCustomAttributes方法判断特性标签是否实现了`IInject`接口

2、只找第一个；若有多个实现`IInject`的特性，注意明确

- `provider`：要判断的成员
- `inject`：inject示例

**返回**：是返回true，否则返回false

#### `GetParameterAttribute`

```csharp
public static IList<IParameter> GetParameterAttribute(this ICustomAttributeProvider provider, out IInject? inject)
```

获取指定成员的实现`IParameter`接口的标签信息

- `provider`
- `inject`：输出参数：打在`provider`上的第一个`IInject`接口实例

#### `CanAsToType`

```csharp
public static bool CanAsToType(this Type to, out string? error)
```

是否能够作为依赖注入的to类型

- `to`
- `error`：不能作为to类型的原因

**返回**：能返回true；否则返回false

#### `IsComponent`

```csharp
public static bool IsComponent(this Type type, out IList<IComponent>? components)
```

是否是依赖注入的实现组件

- `type`
- `components`：输出参数：组件信息

#### `IsComponent`

```csharp
public static bool IsComponent(this Type type, out IList<DIDescriptor>? descriptors)
```

是否是依赖注入的实现组件

- `type`
- `descriptors`：输出参数：组件的依赖注入相关信息

---
