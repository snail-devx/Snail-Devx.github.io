---
layout: default
title: TypeHelper
parent: "Common / Utils"
ancestor: Snail.Utilities
nav_order: 8
---

> 源码 `src/Snail.Utilities/Common/Utils/TypeHelper.cs` · 1 个公开类型 / 6 个公开成员 · [返回包目录](../../README.html)

---

## 类 `TypeHelper`

> 命名空间 `Snail.Utilities.Common.Utils` · 定义于第 10 行

```csharp
public static class TypeHelper
```

`Type`助手类；实现动态加载类型、加载类型属性，做一些缓存逻辑、、、

### 方法

#### `LoadType`

```csharp
public static Type LoadType(in string typeName)
```

获取类型信息

- `typeName`

#### `GetProperties`

```csharp
public static PropertyInfo[] GetProperties(Type type)
```

获取指定类型的属性信息
1、继承父级属性同步带入
2、只取公共+实例级别属性

- `type`

#### `GetFields`

```csharp
public static FieldInfo[] GetFields(Type type)
```

获取指定类型的字典信息
1、继承父级属性同步带入
2、只取公共+实例级别属性

- `type`

#### `CopyPropertyValue`

```csharp
public static TargetType CopyPropertyValue<TargetType>(object source, TargetType target) where TargetType : class
```

将源对象的属性值拷贝给指定的目标对象

1、属性名相同；对象Type一样时

- `source`
- `target`

#### `CreateDelegate`

```csharp
public static MethodDelegate CreateDelegate(MethodInfo method)
```

创建方法的调用委托

1、做性能优化使用；避免频繁使用`Invoke`执行方法

2、外部做好缓存，别针对相同方法进行重复调用

- `method`：要构建委托的方法

**返回**：方法委托

#### `CreateDelegate`

```csharp
public static MethodDelegate CreateDelegate(MethodInfo method, out ParameterInfo[] parameterInfos, out Type? returnType)
```

创建方法的调用委托

1、做性能优化使用；避免频繁使用`Invoke`执行方法

2、外部做好缓存，别针对相同方法进行重复调用

- `method`：要构建委托的方法
- `parameterInfos`：out参数：方法的参数信息
- `returnType`：out参数：方法返回值类型，若为null则为void，无返回值

**返回**：方法委托

---
