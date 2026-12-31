---
layout: default
title: SettingUserDelegate
parent: "Setting / Delegates"
ancestor: Snail.Abstractions
nav_order: 1
---

> 源码 `src/Snail.Abstractions/Setting/Delegates/SettingUserDelegate.cs` · 1 个公开类型 / 0 个公开成员 · [返回包目录](../../README.html)

---

## 委托 `SettingUserDelegate`

> 命名空间 `Snail.Abstractions.Setting.Delegates` · 定义于第 16 行

```csharp
public delegate void SettingUserDelegate(string workspace, string? project, string rsCode, SettingType type, string content)
```

委托：扫描配置

- `workspace`：配置所属工作空间
- `project`：配置所属项目；为null表示工作空间下的资源，如服务器地址配置等
- `rsCode`：配置资源的编码，唯一
- `type`：配置类型，配置文件，后续支持
- `content`：配置内容，根据`type`类型不一样，这里值不同 1、`File`：`content`为文件的绝对路径 2、`Xml`：`content`为xml内容字符串

---
