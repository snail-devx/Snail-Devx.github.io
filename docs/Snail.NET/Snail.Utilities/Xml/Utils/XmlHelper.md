---
layout: default
title: XmlHelper
parent: "Xml / Utils"
ancestor: Snail.Utilities
nav_order: 1
---

> 源码 `src/Snail.Utilities/Xml/Utils/XmlHelper.cs` · 1 个公开类型 / 1 个公开成员 · [返回包目录](../../README.html)

---

## 类 `XmlHelper`

> 命名空间 `Snail.Utilities.Xml.Utils` · 定义于第 8 行

```csharp
public sealed class XmlHelper
```

Xml操作助手类

### 方法

#### `Load`

```csharp
public static XmlDocument Load(string file)
```

加载xml文件

- `file`
- 异常 `ArgumentNullException`：file
- 异常 `FileNotFoundException`：file
- 异常 `IOException`：file

---
