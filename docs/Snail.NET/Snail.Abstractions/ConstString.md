---
layout: default
title: ConstString
parent: Snail.Abstractions
ancestor: Snail.Abstractions
nav_order: 12
---

> 源码 `src/Snail.Abstractions/ConstString.cs` · 1 个公开类型 / 22 个公开成员 · [返回包目录](README.html)

---

## 类 `ConstString`

> 命名空间 `Snail.Abstractions` · 定义于第 6 行

```csharp
public static class ConstString
```

常量字符串类，负责归并程序集中常用的一些字符串值

### 字段

| 名称 | 签名 | 说明 |
| --- | --- | --- |
| `STR_Null` | `public const string STR_Null = "null"` | 字符串：null |
| `STR_True` | `public const string STR_True = "True"` | 字符串：true |
| `STR_False` | `public const string STR_False = "False"` | 字符串：false |
| `STR_Separator` | `public const string STR_Separator = ":"` | 字符串：分隔符，用于切割和拼接字符串 |
| `ENV_AppName` | `public const string ENV_AppName = "AppName"` | 环境变量：应用名称 |
| `ENV_RunType` | `public const string ENV_RunType = "RunType"` | 环境变量：运行环境类型 |
| `Env_DatacenterId` | `public const string Env_DatacenterId = "DatacenterId"` | 环境变量：数据中心ID |
| `Env_WorkerId` | `public const string Env_WorkerId = "WorkerId"` | 环境变量：工作节点ID |
| `MIDDLEWARE_Telemetry` | `public const string MIDDLEWARE_Telemetry = "Telemetry"` | 中间件名称：遥测追踪 |
| `MIDDLEWARE_RunContext` | `public const string MIDDLEWARE_RunContext = "RunContext"` | 中间件名称：运行时上下文 |
| `CONTEXT_TraceId` | `public const string CONTEXT_TraceId = "X-Trace-Id"` | 上下文Key：trace_id |
| `CONTEXT_ParentSpanId` | `public const string CONTEXT_ParentSpanId = "X-Parent-Span-ID"` | 上下文Key：parent_span_id |
| `KEY_RecordData` | `public const string KEY_RecordData = "X-Record-Data"` | Key：是否已记录数据 1、接收数据时，有此标记，说明发送方已经记录了请求数据了，接收后不用重复记录 2、发送请求时，若已经记录了发送数据，则上下文加上此标记，避免接收方重复记录 在http请求的发送时，加上 |
| `DIKEY_Guid` | `public const string DIKEY_Guid = "Guid"` | 依赖注入Key：Guid主键策略 |
| `DIKEY_SnowFlake` | `public const string DIKEY_SnowFlake = "SnowFlake"` | 依赖注入Key：雪花算法主键策略 |
| `DIKEY_FileLogger` | `public const string DIKEY_FileLogger = "FileLogger"` | 依赖注入Key：文件日志记录器 |
| `DIKEY_Redis` | `public const string DIKEY_Redis = "Redis"` | 依赖注入Key：Redis组件，如缓存、分布式锁 |
| `DIKEY_RabbitMQ` | `public const string DIKEY_RabbitMQ = "RabbitMQ"` | 依赖注入Key：RabbitMQ |
| `CULTURE_Default` | `public const string CULTURE_Default = "zh-CN"` | 语言环境：默认 |
| `CULTURE_zhCN` | `public const string CULTURE_zhCN = "zh-CN"` | 语言环境：中文 |
| `CULTURE_enUS` | `public const string CULTURE_enUS = "en-US"` | 语言环境：英语 |
| `BINDINGFLAGS_InsPublic` | `public const BindingFlags BINDINGFLAGS_InsPublic = BindingFlags.Instance \| BindingFlags.Public` | 实例反射绑定标记：Instance+Public |

---
