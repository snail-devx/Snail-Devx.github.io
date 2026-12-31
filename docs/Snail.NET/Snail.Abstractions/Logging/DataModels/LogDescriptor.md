---
layout: default
title: LogDescriptor
parent: "Logging / DataModels"
ancestor: Snail.Abstractions
nav_order: 1
---

> 源码 `src/Snail.Abstractions/Logging/DataModels/LogDescriptor.cs` · 2 个公开类型 / 12 个公开成员 · [返回包目录](../../README.html)

---

## 类 `LogDescriptor`

> 命名空间 `Snail.Abstractions.Logging.DataModels` · 定义于第 9 行

```csharp
public class LogDescriptor
```

日志信息描述器

### 构造方法

| 名称 | 签名 | 说明 |
| --- | --- | --- |
| `LogDescriptor` | `public LogDescriptor() { }` | 默认无参构造方法 |
| `LogDescriptor` | `public LogDescriptor(bool forceLog) => IsForce = forceLog` | 构造方法 |

**`LogDescriptor` 补充说明**

- `forceLog`：此日志是否为强制日志；强制日志，不受系统配置日志层级控制，始终记录

### 属性

| 名称 | 签名 | 说明 |
| --- | --- | --- |
| `Level` | `public required LogLevel Level { init; get; }` | 日志等级 |
| `Title` | `public required string Title { init; get; }` | 日志标题 |
| `LogTag` | `public string? LogTag { init; get; }` | 日志标签：用于进行细致化区分使用，如HTTP日志，Api日志，MQ日志、、、 |
| `Content` | `public string? Content { init; get; }` | 具体的日志内容信息 |
| `AssemblyName` | `public string? AssemblyName { init; get; }` | 程序集名称：哪个程序集下发起的日志记录 |
| `ClassName` | `public string? ClassName { init; get; }` | 类名称：哪个类下发起的日志记录 |
| `MethodName` | `public string? MethodName { init; get; }` | 方法名：哪个方法下发起的日志记录 |
| `Exception` | `public Exception? Exception { init; get; }` | 异常信息：未发生异常，则为null |

---

## 类 `IdLogDescriptor`

> 命名空间 `Snail.Abstractions.Logging.DataModels` · 定义于第 71 行

```csharp
public class IdLogDescriptor : LogDescriptor, IIdentifiable
```

唯一主键日志描述器，多了日志Id约束

### 构造方法

| 名称 | 签名 | 说明 |
| --- | --- | --- |
| `IdLogDescriptor` | `public IdLogDescriptor(bool forceLog = false) : base(forceLog) { }` | 构造方法 |

**`IdLogDescriptor` 补充说明**

- `forceLog`：此日志是否为强制日志；强制日志，不受系统配置日志层级控制，始终记录

### 属性

| 名称 | 签名 | 说明 |
| --- | --- | --- |
| `Id` | `public required string Id { get; init; }` | 日志Id；用于唯一标记本条日志 |

---
