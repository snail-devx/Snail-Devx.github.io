---
layout: default
title: ApplicationExtensions
parent: "Logging / Extensions"
ancestor: Snail.Abstractions
nav_order: 1
---

> 源码 `src/Snail.Abstractions/Logging/Extensions/ApplicationExtensions.cs` · 1 个公开类型 / 6 个公开成员 · [返回包目录](../../README.html)

---

## 类 `ApplicationExtensions`

> 命名空间 `Snail.Abstractions.Logging.Extensions` · 定义于第 12 行

```csharp
public static class ApplicationExtensions
```

`Logging`针对`IApplication`的扩展方法

### 属性

| 名称 | 签名 | 说明 |
| --- | --- | --- |
| `LogLevel` | `public LogLevel LogLevel` | 日志级别 1、从环境变量中取“LogLevel”配置 2、生产环境无配置，默认Info；开发环境无配置，默认Trace 3、配置错误时，强制 Info 级别 |
| `LogStoreDays` | `public int LogStoreDays => app.Setting.GetEnv("LogStoreDays")?.AsInt32() ?? 0` | 日志存储天数 1、从环境变量中取“LogStoreDays”配置 2、配置天数 <=0 时不自动清理；>0 时，配置天数之前的日志，自动清理掉 |

### 方法

#### `AddLogService`

```csharp
public IApplication AddLogService()
```

添加日志服务

1、进行日志相关服务组件检测，如确保`DIKEY_FileLogger`组件存在

#### `LogFile`

```csharp
public bool LogFile(LogDescriptor log)
```

将日志写入到本地文件中

1、使用`DIKEY_FileLogger`为Key的`ILogProvider`组件完成文件日志写入

2、不会进行日志等级有效性验证，推荐用于一些核心组件的兜底，如网络日志写入报错时，使用本地日志做兜底

3、推荐使用前，使用`AddLogService`添加日志服务

- `log`

#### `LogTraceFile`

```csharp
public bool LogTraceFile(string title, string? content)
```

将跟踪日志写入文本文件

1、使用`DIKEY_FileLogger`为Key的`ILogProvider`组件完成文件日志写入

2、推荐用于一些核心组件的兜底，如网络日志写入报错时，使用本地日志做兜底

3、推荐使用前，使用`AddLogService`添加日志服务

- `title`
- `content`

#### `LogErrorFile`

```csharp
public bool LogErrorFile(string title, string? content, Exception? ex = null)
```

将错误日志写入文本文件

1、使用`DIKEY_FileLogger`为Key的`ILogProvider`组件完成文件日志写入

2、推荐用于一些核心组件的兜底，如网络日志写入报错时，使用本地日志做兜底

3、推荐使用前，使用`AddLogService`添加日志服务

- `title`
- `content`
- `ex`

---
