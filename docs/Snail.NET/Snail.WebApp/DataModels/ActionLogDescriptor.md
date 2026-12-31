---
layout: default
title: ActionLogDescriptor
parent: DataModels
ancestor: Snail.WebApp
nav_order: 2
---

> 源码 `src/Snail.WebApp/DataModels/ActionLogDescriptor.cs` · 2 个公开类型 / 4 个公开成员 · [返回包目录](../README.html)

---

## 类 `ActionExecutingLogDescriptor`

> 命名空间 `Snail.WebApp.DataModels` · 定义于第 9 行

```csharp
public sealed class ActionExecutingLogDescriptor : LogDescriptor
```

API动作开始日志描述器

### 属性

| 名称 | 签名 | 说明 |
| --- | --- | --- |
| `HttpMethod` | `public string? HttpMethod { get; init; }` | 请求方法 |
| `Headers` | `public Dictionary<string, string>? Headers { get; init; }` | 请求Headers |
| `RequestURL` | `public string? RequestURL { get; init; } }` | 请求URL地址 |

---

## 类 `ActionExecutedLogDescriptor`

> 命名空间 `Snail.WebApp.DataModels` · 定义于第 29 行

```csharp
public class ActionExecutedLogDescriptor : LogDescriptor, IPerformance
```

API动作完成日志描述器

### 属性

| 名称 | 签名 | 说明 |
| --- | --- | --- |
| `Performance` | `public long? Performance { set; get; } }` | 请求耗时毫秒 |

---
