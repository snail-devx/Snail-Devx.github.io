---
layout: default
title: IActionAttribute
parent: Interfaces
ancestor: Snail.WebApp
nav_order: 1
---

> 源码 `src/Snail.WebApp/Interfaces/IActionAttribute.cs` · 1 个公开类型 / 1 个公开成员 · [返回包目录](../README.html)

---

## 接口 `IActionAttribute`

> 命名空间 `Snail.WebApp.Interfaces` · 定义于第 6 行

```csharp
public interface IActionAttribute
```

接口：API动作特性标签

### 属性

| 名称 | 签名 | 说明 |
| --- | --- | --- |
| `Disabled` | `public bool Disabled { init; get; } }` | 是否禁用此特性标签 1、false，启用；表示此标签生效，并结合请求消息做具体的处理 2、true，禁用；表示此标签不生效 采用禁用逻辑，体现标签打了就生效，特殊需求再禁用的逻辑 |

---
