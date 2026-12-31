---
layout: default
title: IHttpAnalyzer
parent: "Web / Interfaces"
ancestor: Snail.Aspect
nav_order: 1
---

> 源码 `src/Snail.Aspect/Web/Interfaces/IHttpAnalyzer.cs` · 1 个公开类型 / 0 个公开成员 · [返回包目录](../../README.html)

---

## 接口 `IHttpAnalyzer`

> 命名空间 `Snail.Aspect.Web.Interfaces` · 定义于第 12 行

```csharp
public interface IHttpAnalyzer
```

接口约束：Http请求分析器

1、处理http请求url上的动态参数信息

2、配合`HttpAspectAttribute`在进行自动生成HTTP请求接口实现类时，可干预url、body、header等参数值

---
