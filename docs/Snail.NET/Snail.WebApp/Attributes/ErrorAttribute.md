---
layout: default
title: ErrorAttribute
parent: Attributes
ancestor: Snail.WebApp
nav_order: 4
---

> 源码 `src/Snail.WebApp/Attributes/ErrorAttribute.cs` · 1 个公开类型 / 2 个公开成员 · [返回包目录](../README.html)

---

## 类 `ErrorAttribute`

> 命名空间 `Snail.WebApp.Attributes` · 定义于第 11 行

```csharp
public class ErrorAttribute : Attribute, IActionAttribute
```

特性标签：API发生错误时的处理

### 属性

| 名称 | 签名 | 说明 |
| --- | --- | --- |
| `Disabled` | `public bool Disabled { init; get; }` | 是否禁用错误处理 1、为false时，会捕捉错误信息，封装`IErrorCode`对象返回，用以实现错误标准化 2、为true时，调用方接收到的500错误 |
| `ErrorCode` | `public string? ErrorCode { init; get; } }` | 错误编码 1、`Disabled`为false时生效 2、拦截到错误时，基于此编码构建`ErrorCodeDescriptor`对象 3、为null则使用-1 未知错误；传了编码，必须确保存在，否则仍然会报错 |

---
