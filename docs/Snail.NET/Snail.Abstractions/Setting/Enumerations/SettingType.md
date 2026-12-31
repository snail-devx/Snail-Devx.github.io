---
layout: default
title: SettingType
parent: "Setting / Enumerations"
ancestor: Snail.Abstractions
nav_order: 1
---

> 源码 `src/Snail.Abstractions/Setting/Enumerations/SettingType.cs` · 1 个公开类型 / 2 个公开成员 · [返回包目录](../../README.html)

---

## 枚举 `SettingType`

> 命名空间 `Snail.Abstractions.Setting.Enumerations` · 定义于第 6 行

```csharp
public enum SettingType
```

配置类型；用于支持多种不同配置来源。如本地文件，数据库读取xml等等

### 枚举值

| 名称 | 签名 | 说明 |
| --- | --- | --- |
| `File` | `File = 0` | 本地配置文件 |
| `Xml` | `Xml = 10` | XML字符串 |

---
