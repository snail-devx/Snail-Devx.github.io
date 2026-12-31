---
layout: default
title: TypeExtensions
parent: "Common / Extensions"
ancestor: Snail.Utilities
nav_order: 12
---

> 源码 `src/Snail.Utilities/Common/Extensions/TypeExtensions.cs` · 1 个公开类型 / 9 个公开成员 · [返回包目录](../../README.html)

---

## 类 `TypeExtensions`

> 命名空间 `Snail.Utilities.Common.Extensions` · 定义于第 7 行

```csharp
public static class TypeExtensions
```

`Type`扩展方法

### 方法

#### `IsBaseType`

```csharp
public static bool IsBaseType(this Type type)
```

是否是基础数据类型：C#基元类型、String、枚举、值类型

- `type`

#### `IsString`

```csharp
public static bool IsString(this Type type) => type == _stringType
```

是否是String类型

- `type`

#### `IsGenericMakeType`

```csharp
public static bool IsGenericMakeType(this Type type, out Type? definitionType)
```

`type`是否是泛型类型创建

1、即`type`是通过`MakeGenericType`指定泛型参数构建出来的新类型

2、举例List<String>就是基于`List{T}`构建的

- `type`
- `definitionType`：out参数：泛型定义类型，如`List{String}`，则definitiontype=typeof `List{T}`

**返回**：是泛型类型创建的新类型返回true；否则返回false

#### `IsGenericMakeType`

```csharp
public static bool IsGenericMakeType(this Type type, Type definitionType)
```

`type`是否是`definitionType`泛型创建的类型

1、即`type`是通过`MakeGenericType`指定泛型参数构建出来的新类型

2、举例List<String>就是基于`List{T}`构建的

- `type`
- `definitionType`：泛型类型，如 typeof(`List{T}`)

**返回**：是泛型类型`definitionType`创建的新类型返回true；否则返回false

#### `IsList`

```csharp
public static bool IsList(this Type type, out Type? genericArg)
```

是否是 List。如`List{String}`

- `type`
- `genericArg`：集合泛型参数，如`List{String}`，则genericArg=typeof(`string`)

#### `IsArray`

```csharp
public static bool IsArray(this Type type, out Type? genericArg)
```

是否是数组，如String[]

- `type`
- `genericArg`：数组泛型参数，如String[]，则genericArg = typeof(String)

#### `IsNullable`

```csharp
public static bool IsNullable(this Type type, out Type? genericArg)
```

是否是可空类型，如int? bool?

- `type`
- `genericArg`：nullable泛型参数，如bool?，则genericArg=typeof（bool）

#### `IsNullable`

```csharp
public static bool IsNullable(this Type type, Type? targetType)
```

是否是指定类型的可空类型
如判断是否是int?

- `type`
- `targetType`：谁的可空类型，如typeof(int)表示 int的可空类型判断 int?

#### `IsEnumNullable`

```csharp
public static bool IsEnumNullable(this Type type, out Type? genericArg)
```

是否是可空枚举类型

- `type`
- `genericArg`：nullable泛型参数，如 DataType?，则genericArg=typeof（DataType）

---
