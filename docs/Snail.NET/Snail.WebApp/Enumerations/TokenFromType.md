---
layout: default
title: TokenFromType
parent: Enumerations
ancestor: Snail.WebApp
nav_order: 3
---

> 源码 `src/Snail.WebApp/Enumerations/TokenFromType.cs` · 1 个公开类型 / 4 个公开成员 · [返回包目录](../README.html)

---

## 枚举 `TokenFromType`

> 命名空间 `Snail.WebApp.Enumerations` · 定义于第 6 行

```csharp
public enum TokenFromType
```

权限令牌来源类型

### 枚举值

| 名称 | 签名 | 说明 |
| --- | --- | --- |
| `Route` | `Route = 0` | 来自路由参数，默认最后一个参数 |
| `Query` | `Query = 10` | 来自QueryString查询参数 |
| `Header` | `Header = 20` | 来自请求头 |
| `Cookie` | `Cookie = 30` | 来此Cookie |

---
