---
layout: default
title: Log4NetProvider
parent: Snail.Logger
ancestor: Snail.Logger
nav_order: 1
---

> 源码 `src/Snail.Logger/Log4NetProvider.cs` · 1 个公开类型 / 2 个公开成员 · [返回包目录](README.html)

---

## 类 `Log4NetProvider`

> 命名空间 `Snail.Logger` · 定义于第 16 行

```csharp
public sealed class Log4NetProvider : ILogProvider
```

Log4Net实现的日志提供程序

1、从Default工作空间下读取log4net配置，若不存在则采用程序内置的

2、记录日志

### 构造方法

| 名称 | 签名 | 说明 |
| --- | --- | --- |
| `Log4NetProvider` | `public Log4NetProvider(IApplication app)` | 构造方法 |

**`Log4NetProvider` 补充说明**

- `app`

### 方法

#### `Log`

```csharp
bool ILogProvider.Log(LogDescriptor descriptor, ScopeDescriptor? scope, IServerOptions? server)
```

记录日志

**说明 / 注意事项**

针对log4net来说,`server`无任何意义，不会使用

- `descriptor`：要记录的日志信息
- `scope`：日志作用域描述器；用于区分日志组等情况
- `server`：服务器配置选项；为null提供程序自身做默认值处理，或者报错 1、记录器为网络日志时，日志要记录到哪个服务器下，如哪个数据库服务器 2、记录器为本地日志时，采用哪个工作组下的配置，如log4net配置；此时仅`Workspace`生效

**返回**：记录成功；返回true

---
