---
layout: default
title: LowercaseContractResolver
parent: "Common / Components"
ancestor: Snail
nav_order: 2
---

> 源码 `src/Snail/Common/Components/LowercaseContractResolver.cs` · 1 个公开类型 / 1 个公开成员 · [返回包目录](../../README.html)

---

## 类 `LowercaseContractResolver`

> 命名空间 `Snail.Common.Components` · 定义于第 8 行

```csharp
public sealed class LowercaseContractResolver : DefaultContractResolver
```

JSON序列化时，将属性名全小写

### 方法

#### `ResolvePropertyName`

```csharp
protected override string ResolvePropertyName(string propertyName)
```

整理属性名

- `propertyName`

---
