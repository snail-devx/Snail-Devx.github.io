---
layout: default
title: LoggerAttribute
parent: "Logging / Attributes"
ancestor: Snail.Abstractions
nav_order: 1
---

> 源码 `src/Snail.Abstractions/Logging/Attributes/LoggerAttribute.cs` · 1 个公开类型 / 0 个公开成员 · [返回包目录](../../README.html)

---

## 类 `LoggerAttribute`

> 命名空间 `Snail.Abstractions.Logging.Attributes` · 定义于第 13 行

```csharp
public sealed class LoggerAttribute : AccessorAttribute<ILogger, ILogProvider>
```

特性标签：日志记录器 注入器

1、用于依赖注入自动构建`ILogger`实例

2、配置`ILogProvider`参数注入Key，动态构建实例作为`ILogger`构造方法参数值传入

3、暂时不集成服务器地址配置选项参数注入

---
