---
layout: default
title: LogAttribute
parent: Attributes
ancestor: Snail.WebApp
nav_order: 5
---

> 源码 `src/Snail.WebApp/Attributes/LogAttribute.cs` · 1 个公开类型 / 3 个公开成员 · [返回包目录](../README.html)

---

## 类 `LogAttribute`

> 命名空间 `Snail.WebApp.Attributes` · 定义于第 9 行

```csharp
public class LogAttribute : Attribute, IActionAttribute
```

特性标签：API日志记录

### 属性

| 名称 | 签名 | 说明 |
| --- | --- | --- |
| `Disabled` | `public bool Disabled { init; get; }` | 是否禁用日志记录 1、为false时，拦截api进行日志记录，记录请求信息、响应结果等信息 2、为true时，调用方接收到的500错误 |
| `Content` | `public bool Content { init; get; } = true` | 是否记录请求提交数据内容 默认值：true |
| `Header` | `public bool Header { init; get; } = true; }` | 是否记录请求Header 默认值：true |

---
