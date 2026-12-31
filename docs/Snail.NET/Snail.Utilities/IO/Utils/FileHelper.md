---
layout: default
title: FileHelper
parent: "IO / Utils"
ancestor: Snail.Utilities
nav_order: 2
---

> 源码 `src/Snail.Utilities/IO/Utils/FileHelper.cs` · 1 个公开类型 / 1 个公开成员 · [返回包目录](../../README.html)

---

## 类 `FileHelper`

> 命名空间 `Snail.Utilities.IO.Utils` · 定义于第 7 行

```csharp
public sealed class FileHelper
```

文件助手类

### 方法

#### `ThrowIfNotFound`

```csharp
public static void ThrowIfNotFound(string file, string? message = null, [CallerArgumentExpression(nameof(file))] string? paramName = null)
```

文件不存在时抛出异常

- `file`：文件路径；非null、非空
- `message`：异常消息，根据需要自己传递
- `paramName`：参数名，外部默认null即可，内部自动转换
- 异常 `ArgumentNullException`：key为空
- 异常 `FileNotFoundException`

---
