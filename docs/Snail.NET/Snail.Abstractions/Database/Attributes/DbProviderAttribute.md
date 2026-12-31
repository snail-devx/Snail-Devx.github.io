---
layout: default
title: DbProviderAttribute
parent: "Database / Attributes"
ancestor: Snail.Abstractions
nav_order: 3
---

> 源码 `src/Snail.Abstractions/Database/Attributes/DbProviderAttribute.cs` · 2 个公开类型 / 10 个公开成员 · [返回包目录](../../README.html)

---

## 类 `DbProviderAttribute`

> 命名空间 `Snail.Abstractions.Database.Attributes` · 定义于第 14 行

```csharp
public sealed class DbProviderAttribute<Provider> : Attribute, IComponent
```

特性标签：数据库提供程序实现类依赖注入

1、使用`DbType`作为依赖注入的Key值

2、生命周期`Lifetime`默认单例

### 属性

| 名称 | 签名 | 说明 |
| --- | --- | --- |
| `DbType` | `public required DbType DbType { init; get; }` | 数据库类型；将作为依赖注入的Key值 |
| `Lifetime` | `public LifetimeType Lifetime { get; init; } = LifetimeType.Singleton` | 组件生命周期，默认【瞬时】 |

---

## 类 `DbProviderAttribute`

> 命名空间 `Snail.Abstractions.Database.Attributes` · 定义于第 50 行

```csharp
public sealed class DbProviderAttribute : Attribute, IInject, IParameter<IDbServerOptions>
```

特性标签：数据库提供程序的注入配置

1、基于workspace、dbcode自动查找服务器地址信息，生成注入Key，`GetKey`

2、基于worksapce、dbcode自动生成注入参数`IDbServerOptions`，`GetParameter`

### 构造方法

| 名称 | 签名 | 说明 |
| --- | --- | --- |
| `DbProviderAttribute` | `public DbProviderAttribute() { }` | 构造方法 |
| `DbProviderAttribute` | `public DbProviderAttribute(DbType dbType)` | 构造方法 |

**`DbProviderAttribute` 补充说明**

- `dbType`

### 属性

| 名称 | 签名 | 说明 |
| --- | --- | --- |
| `Workspace` | `public string? Workspace { init; get; }` | 数据库服务器所属工作空间 |
| `DbCode` | `public required string DbCode { init; get; }` | 数据库编码 |
| `DbType` | `public DbType? DbType { private init; get; }` | 数据库类型 |
| `Required` | `public bool Required { init; get; }` | 是否是必须的 为true时，若依赖注入构建值为空会报错 |

**`DbType` 补充说明**

**说明 / 注意事项**

除非存在`DbCode`相同的不同数据库类型配置，否则可忽略，会自动匹配值

### 方法

#### `GetKey`

```csharp
string? IInject.GetKey(IDIManager manager)
```

依赖注入Key值，用于DI动态构建实例

1、用于区分同一个源（From）多个实现（to）的情况

2、默认值为null

- `manager`

#### `GetParameter`

```csharp
IDbServerOptions? IParameter<IDbServerOptions>.GetParameter(in IDIManager manager)
```

获取参数值；由外部自己构建

- `manager`：DI管理器实例

---
