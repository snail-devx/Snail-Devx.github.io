---
layout: default
title: TypeProxy
parent: "Dependency / Components"
ancestor: Snail
nav_order: 1
---

> 源码 `src/Snail/Dependency/Components/TypeProxy.cs` · 1 个公开类型 / 7 个公开成员 · [返回包目录](../../README.html)

---

## 类 `TypeProxy`

> 命名空间 `Snail.Dependency.Components` · 定义于第 13 行

```csharp
public sealed class TypeProxy : PoolableObject<Type>
```

类型代理器

1、代理类型构建实例逻辑

2、将`Type`用于实例构建的相关信息缓存起来，加快后续构建性能

3、代理器基于对象池，针对长时间不使用的`Type`类型，做自动清理

### 属性

| 名称 | 签名 | 说明 |
| --- | --- | --- |
| `Constructor` | `public ConstructorInfo Constructor { private init; get; }` | 依赖注入时，执行的构造方法 |
| `Fields` | `public ReadOnlyCollection<FieldInfo>? Fields { private init; get; }` | 依赖注入时，需要初始化的字段集合 |
| `Properties` | `public ReadOnlyCollection<PropertyInfo>? Properties { private init; get; }` | 依赖注入时，需要初始化的属性集合 |
| `Methods` | `public ReadOnlyCollection<MethodInfo>? Methods { private init; get; }` | 依赖注入时，需要执行的方法集合 |

### 方法

#### `GetProxy`

```csharp
public static TypeProxy GetProxy(Type type)
```

获取类型代理器

- `type`

#### `BuildInstance`

```csharp
public object? BuildInstance(IDIManager manager, IParameter[]? parameters)
```

动态构建`Type`实例值

- `manager`
- `parameters`

#### `Dispose`

```csharp
protected override void Dispose(bool disposing)
```

销毁对象

---
