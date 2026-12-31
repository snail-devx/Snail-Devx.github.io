---
layout: default
title: SettingManagerExtensions
parent: "Setting / Extensions"
ancestor: Snail.Abstractions
nav_order: 2
---

> 源码 `src/Snail.Abstractions/Setting/Extensions/SettingManagerExtensions.cs` · 1 个公开类型 / 1 个公开成员 · [返回包目录](../../README.html)

---

## 类 `SettingManagerExtensions`

> 命名空间 `Snail.Abstractions.Setting.Extensions` · 定义于第 8 行

```csharp
public static partial class SettingManagerExtensions
```

`ISettingManager` 相关扩展

### 方法

#### `AnalysisVars`

```csharp
public string AnalysisVars(in string input)
```

解析输入字符串中的变量

1、将环境变量，采用具体的值替换，内部使用`GetEnv`取环境变量值

2、环境变量格式“${环境变量名称}”；如“my name is ${user}”，会将"${user}"替换成 "user" 环境变量值

3、环境变量名称，区分大小写；并确保存在，否则解析时会报错；

- `input`
- 异常 `ApplicationException`：环境变量不存在时

**返回**：解析后的字符串

---
