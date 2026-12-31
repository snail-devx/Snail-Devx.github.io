---
layout: default
title: HttpRequestorAttribute
parent: "Web / Attributes"
ancestor: Snail.Abstractions
nav_order: 2
---

> 源码 `src/Snail.Abstractions/Web/Attributes/HttpRequestorAttribute.cs` · 1 个公开类型 / 0 个公开成员 · [返回包目录](../../README.html)

---

## 类 `HttpRequestorAttribute`

> 命名空间 `Snail.Abstractions.Web.Attributes` · 定义于第 13 行

```csharp
public sealed class HttpRequestorAttribute : AccessorAttribute<IHttpRequestor, IHttpProvider>
```

特性标签：HTTP请求器 注入器

1、用于依赖注入自动构建`IHttpRequestor`实例

2、配置`IHttpProvider`参数注入Key，动态构建实例作为`IHttpRequestor`构造方法参数值传入

3、暂时不集成服务器地址配置选项参数注入

---
