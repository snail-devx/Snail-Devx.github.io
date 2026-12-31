---
layout: default
title: ExpressionExtensions
parent: "Linq / Extensions"
ancestor: Snail.Utilities
nav_order: 1
---

> 源码 `src/Snail.Utilities/Linq/Extensions/ExpressionExtensions.cs` · 1 个公开类型 / 4 个公开成员 · [返回包目录](../../README.html)

---

## 类 `ExpressionExtensions`

> 命名空间 `Snail.Utilities.Linq.Extensions` · 定义于第 9 行

```csharp
public static class ExpressionExtensions
```

`Expression`扩展法昂发

### 方法

#### `IsCompareExpress`

```csharp
public static bool IsCompareExpress(this Expression express)
```

指定表达式是否是 比较 表达式：= != > >= < <=

- `express`

#### `IsAndOrExpress`

```csharp
public static bool IsAndOrExpress(this Expression express)
```

指定表达式是否是 AndAlso、OrElse 表达式：&&  ||

- `express`

#### `GetMember`

```csharp
public static MemberInfo GetMember<DbModel, TField>(this Expression<Func<DbModel, TField>> expression) where DbModel : class
```

获取`DbModel`属性、字段等成员表达式的具体成员信息

1、如表达式为OrderBy(item=>item.Name) 则返回的是 Name 属性信息

- 类型参数 `DbModel`：数据实体
- 类型参数 `TField`：字段数据类型
- `expression`：lambda表达式，示例 item=>item.Name
- 异常 `ApplicationException`：表达式无效会报错，从而确保返回值始终为DbModel的成员信息

**返回**：DbModel的属性成员信息

#### `GetConstValue`

```csharp
public static T? GetConstValue<T>(this Expression express)
```

获取常量表达式中存储值

- 类型参数 `T`：常量值类型
- `express`

---
