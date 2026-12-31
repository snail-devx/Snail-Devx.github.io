---
layout: default
title: ServiceProvider
parent: Components
ancestor: Snail.WebApp
nav_order: 4
---

> 源码 `src/Snail.WebApp/Components/ServiceProvider.cs` · 1 个公开类型 / 7 个公开成员 · [返回包目录](../README.html)

---

## 类 `ServiceProvider`

> 命名空间 `Snail.WebApp.Components` · 定义于第 12 行

```csharp
public sealed class ServiceProvider : Disposable, IServiceProvider, IKeyedServiceProvider, ISupportRequiredService, IServiceScopeFactory, IServiceScope, IDisposable
```

【依赖注入】服务提供程序；用于和`IDIManager`做对接

### 构造方法

| 名称 | 签名 | 说明 |
| --- | --- | --- |
| `ServiceProvider` | `public ServiceProvider(in IServiceCollection services, in IDIManager manager)` | 构造方法 |

**`ServiceProvider` 补充说明**

- `services`：已有的依赖注入实例
- `manager`：依赖注入管理器

### 方法

#### `GetService`

```csharp
object? IServiceProvider.GetService(Type from)
```

获取依赖注入实例

- `from`：依赖注入源类型

#### `GetRequiredService`

```csharp
object ISupportRequiredService.GetRequiredService(Type from)
```

获取依赖注入实例；为null报错

- `from`：依赖注入源类型

#### `GetKeyedService`

```csharp
object? IKeyedServiceProvider.GetKeyedService(Type from, object? keyed)
```

获取依赖注入实例

- `from`：依赖注入源类型
- `keyed`：依赖注入Key值

#### `GetRequiredKeyedService`

```csharp
object IKeyedServiceProvider.GetRequiredKeyedService(Type from, object? keyed)
```

获取依赖注入实例；为null报错

- `from`：依赖注入源类型
- `keyed`：依赖注入Key值

#### `CreateScope`

```csharp
IServiceScope IServiceScopeFactory.CreateScope() => new ServiceProvider(this)
```

创建新的scope作用域实例；基于当前实例创建新作用域实例

#### `Dispose`

```csharp
protected override void Dispose(bool disposing)
```

对象释放

- `disposing`

---
