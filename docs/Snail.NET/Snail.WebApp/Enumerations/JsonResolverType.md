---
layout: default
title: JsonResolverType
parent: Enumerations
ancestor: Snail.WebApp
nav_order: 2
---

> 源码 `src/Snail.WebApp/Enumerations/JsonResolverType.cs` · 1 个公开类型 / 4 个公开成员 · [返回包目录](../README.html)

---

## 枚举 `JsonResolverType`

> 命名空间 `Snail.WebApp.Enumerations` · 定义于第 6 行

```csharp
public enum JsonResolverType
```

枚举：JSON序列化类型

### 枚举值

| 名称 | 签名 | 说明 |
| --- | --- | --- |
| `Default` | `Default = 0` | 保持属性原样输出，不进行大小写转换 |
| `Custom` | `Custom = 1` | 自定义 不满足默认规则的，按此规则处理；然后指定自定义序列化类型 |
| `CamelCase` | `CamelCase = 10` | 驼峰命名：首字母小写 |
| `LowerCase` | `LowerCase = 20` | 属性名全小写 |

---
