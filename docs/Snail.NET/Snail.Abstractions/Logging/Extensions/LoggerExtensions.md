---
layout: default
title: LoggerExtensions
parent: "Logging / Extensions"
ancestor: Snail.Abstractions
nav_order: 2
---

> 源码 `src/Snail.Abstractions/Logging/Extensions/LoggerExtensions.cs` · 1 个公开类型 / 7 个公开成员 · [返回包目录](../../README.html)

---

## 类 `LoggerExtensions`

> 命名空间 `Snail.Abstractions.Logging.Extensions` · 定义于第 10 行

```csharp
public static class LoggerExtensions
```

`ILogger`扩展方法

### 方法

#### `Log`

```csharp
public static bool Log(this ILogger logger, LogLevel level, string title, string? content = null, Exception? ex = null)
```

记录日志

- `logger`：日志记录器
- `level`：日志级别
- `title`：日志标题
- `content`：日志数据
- `ex`：异常对象；未发生异常，传null即可

**返回**：记录成功返回true；否则false

#### `Trace`

```csharp
public static bool Trace(this ILogger logger, string title, string? content = null, Exception? ex = null)
```

记录【Trace】级别日志

- `logger`：日志记录器
- `title`：日志标题
- `content`：日志数据
- `ex`：异常对象；未发生异常，传null即可

**返回**：记录成功返回true；否则false

#### `Debug`

```csharp
public static bool Debug(this ILogger logger, string title, string? content = null, Exception? ex = null)
```

记录【Debug】级别日志

- `logger`：日志记录器
- `title`：日志标题
- `content`：日志数据
- `ex`：异常对象；未发生异常，传null即可

**返回**：记录成功返回true；否则false

#### `Info`

```csharp
public static bool Info(this ILogger logger, string title, string? content = null, Exception? ex = null)
```

记录【Info】级别日志

- `logger`：日志记录器
- `title`：日志标题
- `content`：日志数据
- `ex`：异常对象；未发生异常，传null即可

**返回**：记录成功返回true；否则false

#### `Warn`

```csharp
public static bool Warn(this ILogger logger, string title, string? content = null, Exception? ex = null)
```

记录【Warn】级别日志

- `logger`：日志记录器
- `title`：日志标题
- `content`：日志数据
- `ex`：异常对象；未发生异常，传null即可

**返回**：记录成功返回true；否则false

#### `Error`

```csharp
public static bool Error(this ILogger logger, string title, string? content = null, Exception? ex = null)
```

记录【Error】级别日志

- `logger`：日志记录器
- `title`：日志标题
- `content`：日志数据
- `ex`：异常对象；未发生异常，传null即可

**返回**：记录成功返回true；否则false

#### `System`

```csharp
public static bool System(this ILogger logger, string title, string? content = null, Exception? ex = null)
```

记录【System】级别日志

- `logger`：日志记录器
- `title`：日志标题
- `content`：日志数据
- `ex`：异常对象；未发生异常，传null即可

**返回**：记录成功返回true；否则false

---
