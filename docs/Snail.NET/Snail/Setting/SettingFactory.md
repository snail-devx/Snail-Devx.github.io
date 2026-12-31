---
layout: default
title: SettingFactory
parent: Setting
ancestor: Snail
nav_order: 1
---

> 源码 `src/Snail/Setting/SettingFactory.cs` · 1 个公开类型 / 2 个公开成员 · [返回包目录](../README.html)

---

## 类 `SettingFactory`

> 命名空间 `Snail.Setting` · 定义于第 9 行

```csharp
public static class SettingFactory
```

应用程序配置工厂

### 方法

#### `Config`

```csharp
public static void Config(in Func<ISettingManager> creator)
```

配置 构建器

- `creator`

#### `Create`

```csharp
public static ISettingManager Create() => _managerCreator?.Invoke() ?? new SettingManager()
```

创建一个配置管理器

1、若为进行`Config`配置，则使用默认的配置管理器`SettingManager`

---
