---
layout: default
title: HttpContentExtensions
parent: "Web / Extensions"
ancestor: Snail.Abstractions
nav_order: 2
---

> 源码 `src/Snail.Abstractions/Web/Extensions/HttpContentExtensions.cs` · 1 个公开类型 / 1 个公开成员 · [返回包目录](../../README.html)

---

## 类 `HttpContentExtensions`

> 命名空间 `Snail.Abstractions.Web.Extensions` · 定义于第 8 行

```csharp
public static class HttpContentExtensions
```

`HttpContent`扩展方法

### 方法

#### `AsStringAsync`

```csharp
public static async Task<string> AsStringAsync(this HttpContent content)
```

读取content内容，转换成string字符串

1、兼容utf8这种非标准字符集

- `content`

---
