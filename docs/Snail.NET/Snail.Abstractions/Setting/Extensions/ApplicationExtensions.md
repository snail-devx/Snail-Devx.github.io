---
layout: default
title: ApplicationExtensions
parent: "Setting / Extensions"
ancestor: Snail.Abstractions
nav_order: 1
---

> 源码 `src/Snail.Abstractions/Setting/Extensions/ApplicationExtensions.cs` · 1 个公开类型 / 7 个公开成员 · [返回包目录](../../README.html)

---

## 类 `ApplicationExtensions`

> 命名空间 `Snail.Abstractions.Setting.Extensions` · 定义于第 10 行

```csharp
public static class ApplicationExtensions
```

`Setting`针对`IApplication`的扩展方法

1、将setting的一些入口挂载上去，方便外部使用

### 属性

| 名称 | 签名 | 说明 |
| --- | --- | --- |
| `AppName` | `public string AppName => Default(app.GetEnv(ENV_AppName), Assembly.GetEntryAssembly()!.GetName().Name)!` | 应用名称 1、从环境变量`ENV_AppName`中分析 2、若为空则使用`GetEntryAssembly` |
| `IsProduction` | `public bool IsProduction => "Production".IsEqual(app.Setting.GetEnv(ENV_RunType), ignoreCase: true)` | 是否是【生产环境】 1、从环境变量`ENV_RunType`中分析 2、值为 Production 时，则为生产环境 |
| `DatacenterId` | `public string? DatacenterId => app.Setting.GetEnv(Env_DatacenterId)` | 数据中心Id 1、从环境变量`Env_DatacenterId`中分析 2、用于进行分布式部署时使用，生成唯一主键id时使用 |
| `WorkerId` | `public string? WorkerId => app.Setting.GetEnv(Env_WorkerId)` | 工作节点Id 1、从环境变量`Env_WorkerId`中分析 2、和 DatacenterId 配合，生成唯一主键id时使用 |

### 方法

#### `UseSetting`

```csharp
public IApplication UseSetting(in bool isProject, in string rsCode, SettingUserDelegate user)
```

使用指定的应用程序配置

1、内置使用`Use` 方法

- `isProject`：false读取工作空间下配置；true读取工作空间-项目下的配置
- `rsCode`：配置资源的编码
- `user`：配置使用者

**返回**：自身，链式调用

#### `GetEnv`

```csharp
public string? GetEnv(string name) => app.Setting.GetEnv(name)
```

获取应用程序配置的环境变量值

1、内置使用`GetEnv`方法完成取值

2、请在`Run`之后执行此方法

- `name`：环境变量名称

**返回**：配置值；若不存在返回null

#### `AnalysisVars`

```csharp
public string AnalysisVars(in string input) => app.Setting.AnalysisVars(input)
```

解析输入字符串中的变量

1、将环境变量，采用具体的值替换，内部使用`GetEnv`取环境变量值

2、环境变量格式“${环境变量名称}”；如“my name is ${user}”，会将"${user}"替换成 "user" 环境变量值

3、环境变量名称，区分大小写；并确保存在，否则解析时会报错；

**说明 / 注意事项**

备注事项：

1、内部使用`AnalysisVars`实现，详细规则参照此方法

- `input`
- 异常 `ApplicationException`：环境变量不存在时

**返回**：解析后的字符串

---
