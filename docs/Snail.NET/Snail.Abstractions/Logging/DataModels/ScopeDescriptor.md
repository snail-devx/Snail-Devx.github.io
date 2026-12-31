---
layout: default
title: ScopeDescriptor
parent: "Logging / DataModels"
ancestor: Snail.Abstractions
nav_order: 2
---

> 源码 `src/Snail.Abstractions/Logging/DataModels/ScopeDescriptor.cs` · 1 个公开类型 / 2 个公开成员 · [返回包目录](../../README.html)

---

## 类 `ScopeDescriptor`

> 命名空间 `Snail.Abstractions.Logging.DataModels` · 定义于第 6 行

```csharp
public class ScopeDescriptor
```

日志作用域描述器

### 属性

| 名称 | 签名 | 说明 |
| --- | --- | --- |
| `ContextId` | `public required string ContextId { init; get; }` | 上下文操作Id |
| `ParentId` | `public string? ParentId { init; get; } }` | 日志父级Id，在`Scope`后生成 |

---
