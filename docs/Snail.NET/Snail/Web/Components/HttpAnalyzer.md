---
layout: default
title: HttpAnalyzer
parent: "Web / Components"
ancestor: Snail
nav_order: 1
---

> 源码 `src/Snail/Web/Components/HttpAnalyzer.cs` · 1 个公开类型 / 1 个公开成员 · [返回包目录](../../README.html)

---

## 类 `HttpAnalyzer`

> 命名空间 `Snail.Web.Components` · 定义于第 9 行

```csharp
public class HttpAnalyzer : IHttpAnalyzer
```

默认的`IHttpAnalyzer`请求分析器

### 方法

#### `AnalysisUrl`

```csharp
public virtual Task<string> AnalysisUrl(string url, IDictionary<string, object?>? parameters)
```

分析URL地址

**说明 / 注意事项**

处理时url参数不区分大小写

- `url`：请求url地址
- `parameters`：外部传入的已有参数字典；key为参数名、value为具体参数值

**返回**：处理后的url地址

---
