---
layout: default
title: AuthAttribute
parent: Attributes
ancestor: Snail.WebApp
nav_order: 2
---

> 源码 `src/Snail.WebApp/Attributes/AuthAttribute.cs` · 1 个公开类型 / 3 个公开成员 · [返回包目录](../README.html)

---

## 类 `AuthAttribute`

> 命名空间 `Snail.WebApp.Attributes` · 定义于第 10 行

```csharp
public class AuthAttribute : Attribute, IActionAttribute
```

特性标签：API令牌认证、鉴权

### 属性

| 名称 | 签名 | 说明 |
| --- | --- | --- |
| `Disabled` | `public bool Disabled { init; get; }` | 是否禁用鉴权认证 |
| `TokenFrom` | `public TokenFromType TokenFrom { init; get; } = TokenFromType.Route` | 鉴权令牌数据来源类型 默认值：`Route` |
| `TokenName` | `public string? TokenName { init; get; } }` | 令牌名 1、从哪个参数中取Token令牌值。如令牌从路由取时，路由参数名是什么。 2、请不要带空格，使用格式会强制去掉 默认值：tokenId |

---
