---
layout: default
title: ServiceProviderFactory
parent: Components
ancestor: Snail.WebApp
nav_order: 5
---

> 源码 `src/Snail.WebApp/Components/ServiceProviderFactory.cs` · 1 个公开类型 / 3 个公开成员 · [返回包目录](../README.html)

---

## 类 `ServiceProviderFactory`

> 命名空间 `Snail.WebApp.Components` · 定义于第 8 行

```csharp
public sealed class ServiceProviderFactory : IServiceProviderFactory<IServiceCollection>
```

工厂类：服务提供程序；用于构建依赖注入服务容器和实例构建提供程序

### 构造方法

| 名称 | 签名 | 说明 |
| --- | --- | --- |
| `ServiceProviderFactory` | `public ServiceProviderFactory(IDIManager manager)` | 构造方法 |

**`ServiceProviderFactory` 补充说明**

- `manager`

### 方法

#### `CreateBuilder`

```csharp
IServiceCollection IServiceProviderFactory<IServiceCollection>.CreateBuilder(IServiceCollection services)
```

构建【依赖注入】信息容器

- `services`

#### `CreateServiceProvider`

```csharp
IServiceProvider IServiceProviderFactory<IServiceCollection>.CreateServiceProvider(IServiceCollection services)
```

构建【依赖注入】提供程序；和`IDIManager`桥接入口

- `services`：已有的依赖注入服务集合

---
