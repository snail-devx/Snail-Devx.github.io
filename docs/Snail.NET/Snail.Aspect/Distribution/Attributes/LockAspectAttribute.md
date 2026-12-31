---
layout: default
title: LockAspectAttribute
parent: "Distribution / Attributes"
ancestor: Snail.Aspect
nav_order: 5
---

> 源码 `src/Snail.Aspect/Distribution/Attributes/LockAspectAttribute.cs` · 1 个公开类型 / 4 个公开成员 · [返回包目录](../../README.html)

---

## 类 `LockAspectAttribute`

> 命名空间 `Snail.Aspect.Distribution.Attributes` · 定义于第 18 行

```csharp
public sealed class LockAspectAttribute : Attribute
```

特性标签：锁切面，标记当前类中有需要并发锁

1、约束缓存服务器；此类下的`CacheMethodAttribute`标记的方法进行自动进行缓存操作

2、配合【Snail.Aspect】项目使用，自动为接口生成实现类，并注册为依赖注入组件

**说明 / 注意事项**

-------------------------------------------------------------------------------------------

1、目标项目引入【Snail.Aspect】项目包，并在引用包的条目上增加配置：

    OutputItemType="Analyzer" ReferenceOutputAssembly="true"

2、目标项目文件“PropertyGroup”节点下增加如下配置，即可看到生成的源代码

     <EmitCompilerGeneratedFiles>true</EmitCompilerGeneratedFiles>

### 属性

| 名称 | 签名 | 说明 |
| --- | --- | --- |
| `Workspace` | `public string? Workspace { init; get; }` | 缓存服务器所在工作空间Key值 |
| `Type` | `public string? Type { init; get; }` | 缓存服务器类型；用于对多个服务器做分组用 1、无分组的服务器取null即可 |
| `Code` | `public required string Code { init; get; }` | 缓存服务器编码 |
| `Analyzer` | `public string? Analyzer { init; get; } }` | 并发锁分析器`ILockAnalyzer`的依赖注入Key值 |

**`Analyzer` 补充说明**

**说明 / 注意事项**

不传入则采用默认的分析器

---
