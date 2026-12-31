---
layout: default
title: ActionBaseFilter
parent: Components
ancestor: Snail.WebApp
nav_order: 1
---

> 源码 `src/Snail.WebApp/Components/ActionBaseFilter.cs` · 1 个公开类型 / 19 个公开成员 · [返回包目录](../README.html)

---

## 类 `ActionBaseFilter`

> 命名空间 `Snail.WebApp.Components` · 定义于第 35 行

```csharp
public abstract class ActionBaseFilter : IAsyncActionFilter
```

API请求动作 基础过滤器

集成常用api响应相关功能，并支持外部di覆盖重写实现更精细化逻辑

基于以下特性标签实现具体功能；特性标签查找路径：Action->控制器->依赖注入（Key为null）

1、基于`LogAttribute`配置拦截api，进行请求、响应相关日志记录

2、基于`ErrorAttribute`配置，捕捉api执行过程中的错误信息，根据配置进行错误编码包装

3、基于`ContentAttribute`配置，验证提交数据是否符合格式，如只支持json格式数据提交

4、基于`AuthAttribute`配置，进行api鉴权，验证Token信息

5、基于`ResponseAttribute`配置，拦截api响应数据分析返回数据是否需要进行自定义JSON序列化处理

6、基于`PerformanceAttribute`配置，进行api响应性能追踪，记录到请求结束日志中

### 属性

| 名称 | 签名 | 说明 |
| --- | --- | --- |
| `App` | `protected IApplication App { init; get; } = null!` | 当前应用实例 |
| `ErrorManager` | `protected IErrorCodeManager ErrorManager { init; get; } = null!` | 错误编码管理器 |
| `Logger` | `protected ILogger Logger { init; get; } = null!` | 日志记录器 |

### 字段

| 名称 | 签名 | 说明 |
| --- | --- | --- |
| `JsonResolverMap` | `protected readonly ReadOnlyDictionary<JsonResolverType, IContractResolver> JsonResolverMap = new( new Dictionary<JsonResolverType, IContractResolver>{ // 默认：属性名称保持不变，不做处理 { JsonResolverType.Default, new DefaultContractResolver() }, // 驼峰：首字母小写 { JsonResolverType.CamelCase, new CamelCasePropertyNamesContractResolver () }, // 全小写 { JsonResolverType.LowerCase, new LowercaseContractResolver()}, } )` | JSON序列化配置字典 将常用类型固化实例，避免频繁创建 |

### 方法

#### `OnActionExecutionAsync`

```csharp
async Task IAsyncActionFilter.OnActionExecutionAsync(ActionExecutingContext request, ActionExecutionDelegate next)
```

异步执行具体的API

- `request`：请求上下文
- `next`

#### `GetAtrtibute`

```csharp
protected virtual T? GetAtrtibute<T>(in ActionExecutingContext request) where T : Attribute
```

获取api动作标注的特性标签

获取优先级：Action->控制器->依赖注入（Key为null）

- 类型参数 `T`
- `request`：请求上下文

#### `RunAttributeTask`

```csharp
protected virtual async Task RunAttributeTask(ActionAttributeTask<IActionAttribute>[] tasks)
```

运行【API动作标签任务】

执行`Task`时，若返回非null，自动执行await，然后再执行下一任务

- `tasks`

#### `AnalysisActionName`

```csharp
protected virtual string AnalysisActionName(in ActionExecutingContext request)
```

分析请求Action名称

#### `AnalysisActionTag`

```csharp
protected virtual string AnalysisActionTag(in ActionExecutingContext request)
```

分析请求Action标签

1、分析`ActionAttribute`特性标签取值

2、无特性标签时，直接返回 API

- `request`

#### `RunNext`

```csharp
protected virtual Task<ActionExecutedContext> RunNext(in ActionExecutionDelegate next) => next()
```

执行过滤器的 next 动作方法，完成实际业务api调用

在内置的逻辑出来完成执行此方法，外部可重写完成自定义逻辑处理

- `next`

#### `SetResponse`

```csharp
protected virtual void SetResponse<T>(ActionExecutingContext request, ActionExecutedContext? response, T? result) where T : IActionResult
```

设置响应结果

1、`response`非null时，设置给`Result`，并强制将`Exception`置null

2、`response`为null时，设置给`Result`

- 类型参数 `T`
- `request`：请求上下文
- `response`：响应结果上下文；未执行具体api操作时为null
- `result`

#### `CaptureLog`

```csharp
protected virtual async Task? CaptureLog(ActionExecutingContext request, LogAttribute attr)
```

记录API开始日志

`Disabled`为false时才会调用此方法

- `request`：请求上下文
- `attr`

#### `BuildPostContent`

```csharp
protected virtual async Task<string?> BuildPostContent(HttpRequest request, LogAttribute attr)
```

构建Post提交数据内容

用于做日志记录使用

- `request`
- `attr`

#### `CaptureLog`

```csharp
protected virtual Task? CaptureLog(ActionExecutingContext request, ActionExecutedContext? response, LogAttribute attr, Exception? ex, DateTime start)
```

记录API结束日志

`Disabled`为false时才会调用此方法

- `request`：请求上下文
- `response`：响应结果上下文；未执行具体api操作时为null
- `attr`：日志请求标签
- `ex`：请求异常信息；发生异常时非null
- `start`：请求开始时间

#### `CaptureContent`

```csharp
protected virtual Task? CaptureContent(ActionExecutingContext request, ContentAttribute attr)
```

验证API提交数据

`Disabled`为false时才会调用此方法

- `request`：请求上下文
- `attr`

**返回**：若为异步，则返回非null Task对象

#### `CaptureAuth`

```csharp
protected abstract Task? CaptureAuth(ActionExecutingContext request, AuthAttribute attr)
```

处理API鉴权验证

`Disabled`为false时才会调用此方法

抽象方法，需要外部做自己的实现

- `request`：请求上下文
- `attr`

**返回**：若为异步，则返回非null Task对象

#### `CaptureError`

```csharp
protected virtual Task? CaptureError(ActionExecutingContext request, ActionExecutedContext? response, ErrorAttribute attr, Exception ex)
```

处理API响应异常

`Disabled`为false时才会调用此方法

**说明 / 注意事项**

若启用了日志，外部会自动将性能信息写入日志中；不用在此方法中处理

- `request`：请求上下文
- `response`：响应结果上下文；未执行具体api操作时为null
- `attr`
- `ex`：错误异常对象

**返回**：若为异步，则返回非null Task对象

#### `CaptureResponse`

```csharp
protected virtual Task? CaptureResponse(ActionExecutingContext request, ActionExecutedContext? response, ResponseAttribute attr)
```

处理API响应结果

`Disabled`为false时才会调用此方法

- `request`：请求上下文
- `response`：响应结果上下文；未执行具体api操作时为null
- `attr`

**返回**：若为异步，则返回非null Task对象

#### `CapturePerformance`

```csharp
protected virtual Task? CapturePerformance(ActionExecutingContext request, PerformanceAttribute attr, DateTime start)
```

追踪API响应性能

`Disabled`为false时才会调用此方法

**说明 / 注意事项**

若启用了日志，外部会自动将性能信息写入日志中；不用在此方法中处理

- `request`：请求上下文
- `attr`
- `start`：api请求开始时间

**返回**：若为异步，则返回非null Task对象

---
