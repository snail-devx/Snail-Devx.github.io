---
layout: default
title: RequiredAttribute
parent: "General / Attributes"
ancestor: Snail.Aspect
nav_order: 2
---

> 源码 `src/Snail.Aspect/General/Attributes/RequiredAttribute.cs` · 1 个公开类型 / 1 个公开成员 · [返回包目录](../../README.html)

---

## 类 `RequiredAttribute`

> 命名空间 `Snail.Aspect.General.Attributes` · 定义于第 14 行

```csharp
public sealed class RequiredAttribute : Attribute
```

特性标签：必填（null+长度）验证

1、null验证：如 int?，class和interface；为null验证失败

2、null+长度验证：string、Array、List、Dictionary，为null或者空对象时验证失败

2、配合`ValidateAspectAttribute`使用

**说明 / 注意事项**

仅支持在方法参数中，构造方法中的参数、属性、字段标记暂不支持

### 构造方法

| 名称 | 签名 | 说明 |
| --- | --- | --- |
| `RequiredAttribute` | `public RequiredAttribute(string? message = null)` | 构造方法 |

**`RequiredAttribute` 补充说明**

- `message`：验证失败时的错误消息

---
