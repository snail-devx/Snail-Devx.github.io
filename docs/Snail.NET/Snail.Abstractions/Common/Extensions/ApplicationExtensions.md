---
layout: default
title: ApplicationExtensions
parent: "Common / Extensions"
ancestor: Snail.Abstractions
nav_order: 1
---

> 源码 `src/Snail.Abstractions/Common/Extensions/ApplicationExtensions.cs` · 1 个公开类型 / 3 个公开成员 · [返回包目录](../../README.html)

---

## 类 `ApplicationExtensions`

> 命名空间 `Snail.Abstractions.Common.Extensions` · 定义于第 11 行

```csharp
public static class ApplicationExtensions
```

`IApplication`的通用扩展方法

### 方法

#### `AddBootstrapperService`

```csharp
public static IApplication AddBootstrapperService(this IApplication app)
```

添加【引导程序】服务

- `app`

#### `AddCronTaskerService`

```csharp
public static IApplication AddCronTaskerService(this IApplication app)
```

添加【定时任务执行者】服务

- `app`

#### `RunCronTasker`

```csharp
public static IApplication RunCronTasker(this IApplication app, ICronTasker tasker)
```

运行一个【定时任务执行者】

**说明 / 注意事项**

请在`OnRun`事件后执行此方法

1、复杂业务场景优先推荐使用`AddCronTaskerService`服务方式；

2、简单业务场景推荐此方法，可将其他功能逻辑和定时逻辑集成到一个class组件

- `app`
- `tasker`：定时任务执行者

---
