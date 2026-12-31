---
layout: default
title: HttpAspectAttribute
parent: "Web / Attributes"
ancestor: Snail.Aspect
nav_order: 1
---

> 源码 `src/Snail.Aspect/Web/Attributes/HttpAspectAttribute.cs` · 1 个公开类型 / 5 个公开成员 · [返回包目录](../../README.html)

---

## 类 `HttpAspectAttribute`

> 命名空间 `Snail.Aspect.Web.Attributes` · 定义于第 20 行

```csharp
public sealed class HttpAspectAttribute : Attribute
```

特性标签：HTTP请求，标记当前interface是为了发送HTTP请求使用

1、内部所有方法都是用于发送http请求的

2、配合【Snail.Aspect】项目使用，自动为接口生成实现类，并注册为依赖注入组件

3、可使用`Analyzer`实现内部请求相关处理，如分析替换url上的参数信息

**说明 / 注意事项**

-------------------------------------------------------------------------------------------

1、目标项目引入【Snail.Aspect】项目包，并在引用包的条目上增加配置：

  OutputItemType="Analyzer" ReferenceOutputAssembly="true"

2、目标项目文件“PropertyGroup”节点下增加如下配置，即可看到生成的源代

  <EmitCompilerGeneratedFiles>true</EmitCompilerGeneratedFiles>

3、class时，仅支持abstract标记class

### 属性

| 名称 | 签名 | 说明 |
| --- | --- | --- |
| `Workspace` | `public string? Workspace { init; get; }` | HTTP请求目标服务器所在工作空间Key值 1、为null根据实际需要走默认值或者报错 |
| `Type` | `public string? Type { init; get; }` | HTTP请求目标服务器类型；用于对多个服务器做分组用 1、无分组的服务器取null即可 2、如http请求服务器，可分为http、https、sdk等分组，做不同用途使用 |
| `Code` | `public required string Code { init; get; }` | HTTP请求目标服务器编码 |
| `Analyzer` | `public string? Analyzer { init; get; }` | HTTP请求分析器`IHttpAnalyzer`的依赖注入Key值 |
| `Options` | `public string? Options { init; get; } }` | HTTP请求配置选项的DI注入Key值 用于取 Snail.Abstractions.Web.Interfaces.IHttpOptions 实例 |

**`Analyzer` 补充说明**

**说明 / 注意事项**

不传入则采用默认的分析器

---
