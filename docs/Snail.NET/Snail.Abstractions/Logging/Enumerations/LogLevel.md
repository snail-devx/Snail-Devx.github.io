---
layout: default
title: LogLevel
parent: "Logging / Enumerations"
ancestor: Snail.Abstractions
nav_order: 1
---

> 源码 `src/Snail.Abstractions/Logging/Enumerations/LogLevel.cs` · 1 个公开类型 / 6 个公开成员 · [返回包目录](../../README.html)

---

## 枚举 `LogLevel`

> 命名空间 `Snail.Abstractions.Logging.Enumerations` · 定义于第 6 行

```csharp
public enum LogLevel
```

日志等级枚举

### 枚举值

| 名称 | 签名 | 说明 |
| --- | --- | --- |
| `Trace` | `Trace = 0` | 跟踪日志；如性能跟踪；调用方法前后性能追踪等 |
| `Debug` | `Debug = 10` | 调试 |
| `Info` | `Info = 20` | 信息日志。程序正常运行时使用；正常的流水信息记录 |
| `Warn` | `Warn = 30` | 警告日志。程序未按预期运行时使用，但并不是错误，如:用户登录密码错误 |
| `Error` | `Error = 40` | 错误日志；程序出错误时使用，如:IO操作失败 |
| `System` | `System = 50` | 系统级别日志；程序验证问题，如磁盘已满；删除业务数据时的日志留存等 |

---
