---
layout: default
title: ActionAttribute
parent: Attributes
ancestor: Snail.WebApp
nav_order: 1
---

> 源码 `src/Snail.WebApp/Attributes/ActionAttribute.cs` · 1 个公开类型 / 2 个公开成员 · [返回包目录](../README.html)

---

## 类 `ActionAttribute`

> 命名空间 `Snail.WebApp.Attributes` · 定义于第 8 行

```csharp
public class ActionAttribute : Attribute
```

特性标签：Action动作基础标签

约束API动作标签，如api，devapi，openapi、、、

### 属性

| 名称 | 签名 | 说明 |
| --- | --- | --- |
| `Name` | `public string? Name { init; get; }` | 动作名称 不传入时，基于控制器分析名称 |
| `Tag` | `public string? Tag { init; get; } }` | 动作标签 |

---
