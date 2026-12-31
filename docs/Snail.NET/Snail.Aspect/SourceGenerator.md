---
layout: default
title: SourceGenerator
parent: Snail.Aspect
ancestor: Snail.Aspect
nav_order: 5
---

> 源码 `src/Snail.Aspect/SourceGenerator.cs` · 1 个公开类型 / 1 个公开成员 · [返回包目录](README.html)

---

## 类 `SourceGenerator`

> 命名空间 `Snail.Aspect` · 定义于第 20 行

```csharp
public sealed class SourceGenerator : IIncrementalGenerator
```

源码生成器

1、自动为打了`HttpAspectAttribute`标签的Interface生成实现class，并注册为组件

### 方法

#### `Initialize`

```csharp
void IIncrementalGenerator.Initialize(IncrementalGeneratorInitializationContext context)
```

初始化；用于遍历分析语法

- `context`

---
