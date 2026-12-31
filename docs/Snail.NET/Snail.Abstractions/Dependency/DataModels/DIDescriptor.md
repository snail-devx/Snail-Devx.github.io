---
layout: default
title: DIDescriptor
parent: "Dependency / DataModels"
ancestor: Snail.Abstractions
nav_order: 1
---

> 源码 `src/Snail.Abstractions/Dependency/DataModels/DIDescriptor.cs` · 3 个公开类型 / 12 个公开成员 · [返回包目录](../../README.html)

---

## 类 `DIDescriptor`

> 命名空间 `Snail.Abstractions.Dependency.DataModels` · 定义于第 6 行

```csharp
public class DIDescriptor
```

依赖注入描述器

### 构造方法

| 名称 | 签名 | 说明 |
| --- | --- | --- |
| `DIDescriptor` | `public DIDescriptor(in string? key, in Type from, in LifetimeType lifetime, in Type to)` | 构造方法：源类型和目标类型 |
| `DIDescriptor` | `public DIDescriptor(in string? key, in Type from, in LifetimeType lifetime, in Func<IDIManager, object?> toFunc)` | 构造方法：源类型和目标构建委托 |
| `DIDescriptor` | `public DIDescriptor(in string? key, in Type from, in LifetimeType lifetime, object instance)` | 构造方法：源类型和目标实例 |

**`DIDescriptor` 补充说明**

- `key`：依赖注入Key值；唯一
- `from`：依赖注入源类型
- `lifetime`：依赖注入实现类生命周期
- `to`：依赖注入实现类类型；确保to能够实例化构建from

**`DIDescriptor` 补充说明**

- `key`：依赖注入Key值；唯一
- `from`：依赖注入源类型
- `lifetime`：依赖注入实现类生命周期
- `toFunc`：构建to实例的委托方法

**`DIDescriptor` 补充说明**

- `key`：依赖注入Key值；唯一
- `from`：依赖注入源类型
- `lifetime`：依赖注入实现类生命周期
- `instance`：对象实例；内部转换成 Func委托：manager=>instance

### 属性

| 名称 | 签名 | 说明 |
| --- | --- | --- |
| `Key` | `public string? Key { protected init; get; }` | 依赖注入Key值，用于DI动态构建实例 |
| `From` | `public Type From { protected init; get; }` | 依赖注入源类型 |
| `Lifetime` | `public LifetimeType Lifetime { protected init; get; }` | 生命周期，默认【瞬时】 |
| `To` | `public Type? To { protected init; get; }` | 实现类的类型。和`ToFunc`互斥 |
| `ToFunc` | `public Func<IDIManager, object?>? ToFunc { protected init; get; }` | 实现类的实例构建委托，构建实例时，调用此委托完成实例构建。和`To`”互斥 |

---

## 类 `DIDescriptor`

> 命名空间 `Snail.Abstractions.Dependency.DataModels` · 定义于第 207 行

```csharp
public class DIDescriptor<T> : DIDescriptor where T : class
```

【泛型依赖】注入描述器

- 类型参数 `T`：依赖注入源、目标类型

### 构造方法

| 名称 | 签名 | 说明 |
| --- | --- | --- |
| `DIDescriptor` | `public DIDescriptor(in string? key, in LifetimeType lifetime) : base(key, typeof(T), lifetime, typeof(T))` | 构造方法 |
| `DIDescriptor` | `public DIDescriptor(in string? key, in LifetimeType lifetime, Func<IDIManager, T?> toFunc) : base(key, typeof(T), lifetime, toFunc == null ? null! : toFunc.Invoke)` | 构造方法；Func委托实现to示例构建 |
| `DIDescriptor` | `public DIDescriptor(in string? key, in LifetimeType lifetime, T instance) : base(key, typeof(T), lifetime, instance)` | 构造方法：源类型和目标实例 |

**`DIDescriptor` 补充说明**

- `key`：依赖注入Key值；唯一
- `lifetime`：依赖注入实现类生命周期

**`DIDescriptor` 补充说明**

- `key`：依赖注入Key值；唯一
- `lifetime`：依赖注入实现类生命周期
- `toFunc`：构建to实例的委托方法

**`DIDescriptor` 补充说明**

- `key`：依赖注入Key值；唯一
- `lifetime`：依赖注入实现类生命周期
- `instance`：对象实例；内部转换成 Func委托：manager=>instance

---

## 类 `DIDescriptor`

> 命名空间 `Snail.Abstractions.Dependency.DataModels` · 定义于第 242 行

```csharp
public class DIDescriptor<FromType, ToType> : DIDescriptor where ToType : class, FromType
```

泛型依赖注入描述器；自动获取From和Type值

- 类型参数 `FromType`：依赖注入源类型
- 类型参数 `ToType`：依赖注入实现类型

### 构造方法

| 名称 | 签名 | 说明 |
| --- | --- | --- |
| `DIDescriptor` | `public DIDescriptor(in string? key, in LifetimeType lifetime) : base(key, typeof(FromType), lifetime, typeof(ToType))` | 构造方法 |

**`DIDescriptor` 补充说明**

**说明 / 注意事项**

执行【 base(key, typeof(T), lifetime, typeof(T), checkType: false)】不检查类型，有弊端

1、如直接from来个静态方法、抽象方法，这种情况完全外部自己负责

- `key`：依赖注入Key值；唯一
- `lifetime`：依赖注入实现类生命周期

---
