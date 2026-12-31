---
layout: default
title: Logger
parent: Logging
ancestor: Snail
nav_order: 1
---

> 源码 `src/Snail/Logging/Logger.cs` · 1 个公开类型 / 4 个公开成员 · [返回包目录](../README.html)

---

## 类 `Logger`

> 命名空间 `Snail.Logging` · 定义于第 15 行

```csharp
public sealed class Logger : ILogger
```

日志记录器

### 构造方法

| 名称 | 签名 | 说明 |
| --- | --- | --- |
| `Logger` | `public Logger([Inject(Required = true)] IApplication app, [Inject(Required = true)] IDIManager di, IServerOptions? server = null, ILogProvider? provider = null)` | 构造方法 |

**`Logger` 补充说明**

- `app`：应用程序实例
- `di`
- `server`：日志服务器配置选项；为null提供程序自身做默认值处理，或者报错 1、记录器为网络日志时，日志要记录到哪个服务器下，如哪个数据库服务器 2、记录器为本地日志时，采用哪个工作组下的配置，如log4net配置；此时仅`Workspace`生效
- `provider`：日志记录提供程序，为null则表示系统系统默认；除非想做定制，否则忽略即可

### 方法

#### `IsEnable`

```csharp
public bool IsEnable(LogLevel level, bool forceLog = false)
```

日志级别是否可用；不可用将不记录此级别日志

- `level`：日志级别
- `forceLog`：是否是【强制】日志

**返回**：可用返回true；否则返回false

#### `Log`

```csharp
bool ILogger.Log(LogDescriptor descriptor)
```

记录日志

- `descriptor`：要记录的日志信息

**返回**：记录成功；返回true

#### `Scope`

```csharp
ILogger ILogger.Scope(string title, string? content)
```

创建新作用域日志记录器

1、基于`title`创建一条唯一主键Id标记日志，后续日志将归属于此Id组，和其他日志区分开

2、一般在进行多线程操作时，子线程之间日志做归组使用，方便查看日志层级

- `title`：日志标题；将作为后续日志组的组名
- `content`：日志内容；日志组日志的内容信息

**返回**：新的日志管理，此管理器下的日志合并到同一组中

---
