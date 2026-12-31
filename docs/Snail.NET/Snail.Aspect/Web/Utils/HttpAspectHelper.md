---
layout: default
title: HttpAspectHelper
parent: "Web / Utils"
ancestor: Snail.Aspect
nav_order: 1
---

> 源码 `src/Snail.Aspect/Web/Utils/HttpAspectHelper.cs` · 1 个公开类型 / 1 个公开成员 · [返回包目录](../../README.html)

---

## 类 `HttpAspectHelper`

> 命名空间 `Snail.Aspect.Web.Utils` · 定义于第 11 行

```csharp
public static class HttpAspectHelper
```

HTTP切面编程助手类；用于运行时辅助执行HTTP操作

### 方法

#### `AnalysisHttpUrl`

```csharp
public async static Task<string> AnalysisHttpUrl(IHttpAnalyzer analyzer, string url, IDictionary<string, object?>? parameters)
```

分析HTTP请求的Url地址，根据需要执行解析器

- `analyzer`
- `url`
- `parameters`
- 异常 `ArgumentNullException`

---
