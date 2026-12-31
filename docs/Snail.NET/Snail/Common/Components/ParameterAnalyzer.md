---
layout: default
title: ParameterAnalyzer
parent: "Common / Components"
ancestor: Snail
nav_order: 4
---

> 源码 `src/Snail/Common/Components/ParameterAnalyzer.cs` · 1 个公开类型 / 5 个公开成员 · [返回包目录](../../README.html)

---

## 类 `ParameterAnalyzer`

> 命名空间 `Snail.Common.Components` · 定义于第 10 行

```csharp
public partial class ParameterAnalyzer
```

参数分析器

1、分析字符串中的动态参数，进行参数替换；从而生成实际字符串数据

2、如 {name} 将被识别为name参数；然后从传入的name参数值替换字符串中的{name}

3、支持外部指定 参数识别 规则，默认为 {parameter}

### 构造方法

| 名称 | 签名 | 说明 |
| --- | --- | --- |
| `ParameterAnalyzer` | `public ParameterAnalyzer()` | 构造方法：采用默认参数匹配规则 {name} |
| `ParameterAnalyzer` | `public ParameterAnalyzer(Regex rule)` | 构造方法：可指定参数匹配规则 |

**`ParameterAnalyzer` 补充说明**

- `rule`

### 属性

| 名称 | 签名 | 说明 |
| --- | --- | --- |
| `Rule` | `public Regex Rule { init; get; }` | 参数匹配规则 |

### 字段

| 名称 | 签名 | 说明 |
| --- | --- | --- |
| `DEFAULT` | `public static readonly ParameterAnalyzer DEFAULT = new()` | 默认的参数解析器 |

### 方法

#### `Analysis`

```csharp
public string? Analysis(string? str, IDictionary<string, object?>? parameters)
```

解析参数

1、将`str`中的参数使用`parameters`中值替换

- `str`
- `parameters`：参数字典；key为参数名，value为参数值

---
