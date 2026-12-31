---
layout: default
title: WebApplication
parent: Snail.WebApp
ancestor: Snail.WebApp
nav_order: 7
---

> 源码 `src/Snail.WebApp/WebApplication.cs` · 1 个公开类型 / 5 个公开成员 · [返回包目录](README.html)

---

## 类 `WebApplication`

> 命名空间 `Snail.WebApp` · 定义于第 19 行

```csharp
public class WebApplication : Application, IApplication
```

网络应用程序：启动`Run`时，执行顺序如下

内部执行顺序：

1、内置服务注册（在app构造方法执行）

2、扫描程序集，扫描`Type`完成特定`Attribute`分析注册，触发`OnScan`事件

3、读取应用程序配置，外部通过`Use`使用配置

4、自定义服务注册；触发`OnRegister`事件，用于完成个性化di替换等

5、自定义服务注册完成；触发`OnRegistered`事件，用于进行一些服务、组件预热

6、Web应用程序构建：依次触发`OnBuild`、`OnController`、`OnBuilded`事件，进行控制器、网络中间件等配置

7、应用程序构建；触发`OnBuild`、`OnBuilded`事件，进行控制器、网络中间件等配置

8、服务启动；触发`OnRun`，运行WebApp应用

### 构造方法

| 名称 | 签名 | 说明 |
| --- | --- | --- |
| `WebApplication` | `public WebApplication(string[] args, IInitializer<WebApplication>? initializer = null) : base()` | 构造方法 |

**`WebApplication` 补充说明**

- `args`：程序启动时传入参数
- `initializer`：初始化器，用于监听app的事件，进行程序默认初始化；为null则使用`WebAppInitializer`

### 事件

| 名称 | 签名 | 说明 |
| --- | --- | --- |
| `OnBuild` | `public event Action<WebApplicationBuilder, IDIManager>? OnBuild` | 事件：应用构建时 1、触发时机：`OnRegistered` 之后 2、用途说明：进行`WebApplicationBuilder` 进行自定义配置，如自定义Host宿主相关配置，添加后台任务等等 3、参数说明： - `WebApplicationBuilder` 应用程序实例 - `IDIManager` 为根服务注入实例 |
| `OnController` | `public event Action<IMvcBuilder, IDIManager>? OnController` | 事件：配置Web应用控制器 1、触发时机：`OnBuild`事件后，构建控制器时 2、用途说明：对配置好的控制器增加功能，如自定义序列化和反序列化 3、参数说明： - `IMvcBuilder`mvc构建器实例 - `IDIManager` 为根服务注入实例 4、备注说明： - 实际属于`OnBuild`事件内部逻辑，这里为了体现【控制器】概念和简化外部逻辑，单独抽取此事件 - 触发此事件前会执行.AddControllers().AddControllersAsServices()等进行基础配置 |
| `OnBuilded` | `public event Action<Microsoft.AspNetCore.Builder.WebApplication, IDIManager>? OnBuilded` | 事件：应用构建完成后 1、触发时机：`OnController` 之后 2、用途说明：进行`WebApplication`配置，如站点跨域，HTTP请求中间件 3、参数说明： - `WebApplication` 应用程序实例 - `IDIManager` 为根服务注入实例 |

### 方法

#### `StartBuild`

```csharp
protected override void StartBuild()
```

启动应用构建

---
