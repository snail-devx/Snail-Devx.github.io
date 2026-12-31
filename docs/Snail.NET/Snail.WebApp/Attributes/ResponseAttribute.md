---
layout: default
title: ResponseAttribute
parent: Attributes
ancestor: Snail.WebApp
nav_order: 7
---

> 源码 `src/Snail.WebApp/Attributes/ResponseAttribute.cs` · 1 个公开类型 / 4 个公开成员 · [返回包目录](../README.html)

---

## 类 `ResponseAttribute`

> 命名空间 `Snail.WebApp.Attributes` · 定义于第 11 行

```csharp
public class ResponseAttribute : Attribute, IActionAttribute
```

特性标签：API响应结果处理

### 属性

| 名称 | 签名 | 说明 |
| --- | --- | --- |
| `Disabled` | `public bool Disabled { init; get; }` | 是否禁用响应结果处理 1、为false时，拦截api响应结果，进行json序列化等操作 2、为true时，忽略响应结果处理，保持原样返回 响应发生异常时，忽略响应结果处理 |
| `JsonResolver` | `public JsonResolverType JsonResolver { init; get; }` | JSON序列化解析类型 1、如将返回结果进行驼峰序列化 2、若返回结果不是json类型不会进行格式化 3、若传入`Custom`，则确保`JsonCustomResolver`能够依赖注入，否则无效 |
| `JsonIgnoreNullValue` | `public bool JsonIgnoreNullValue { init; get; }` | JSON序列化时，忽略Null值 1、为true时，如{key:null,value:1}序列化后则为{value:1} 2、为false时，保持原样输出 |
| `JsonCustomResolver` | `public string? JsonCustomResolver { init; get; } }` | JSON序列化自定义解析 1、传入`IContractResolver`的依赖注入Key值 2、`Custom`时生效 |

---
