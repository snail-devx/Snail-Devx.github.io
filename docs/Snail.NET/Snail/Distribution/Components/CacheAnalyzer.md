---
layout: default
title: CacheAnalyzer
parent: "Distribution / Components"
ancestor: Snail
nav_order: 1
---

> 源码 `src/Snail/Distribution/Components/CacheAnalyzer.cs` · 1 个公开类型 / 2 个公开成员 · [返回包目录](../../README.html)

---

## 类 `CacheAnalyzer`

> 命名空间 `Snail.Distribution.Components` · 定义于第 10 行

```csharp
public class CacheAnalyzer : ICacheAnalyzer
```

缓存分析器

### 方法

#### `AnalysisMasterKey`

```csharp
string? ICacheAnalyzer.AnalysisMasterKey(string? masterKey, IDictionary<string, object?>? parameters)
```

缓存数据主Key

- `masterKey`：缓存主Key；详细参照：`MasterKey`
- `parameters`：外部传入的已有参数字典；key为参数名、value为具体参数值

#### `AnalysisDataKeyPrefix`

```csharp
string? ICacheAnalyzer.AnalysisDataKeyPrefix(string? dataKeyPrefix, IDictionary<string, object?>? parameters)
```

分析数据key值前缀

- `dataKeyPrefix`：数据key值前缀；详细参照：`DataKeyPrefix`
- `parameters`：外部传入的已有参数字典；key为参数名、value为具体参数值

---
