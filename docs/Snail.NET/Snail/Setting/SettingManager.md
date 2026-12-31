---
layout: default
title: SettingManager
parent: Setting
ancestor: Snail
nav_order: 2
---

> 源码 `src/Snail/Setting/SettingManager.cs` · 1 个公开类型 / 4 个公开成员 · [返回包目录](../README.html)

---

## 类 `SettingManager`

> 命名空间 `Snail.Setting` · 定义于第 16 行

```csharp
public sealed class SettingManager : ISettingManager
```

应用程序配置管理器：基于文件完成配置管理

### 构造方法

| 名称 | 签名 | 说明 |
| --- | --- | --- |
| `SettingManager` | `public SettingManager()` | 默认无参构造方法 |

### 方法

#### `Use`

```csharp
ISettingManager ISettingManager.Use(in bool isProject, in string rsCode, SettingUserDelegate user)
```

使用用应用程序的指定配置配置

1、监听什么配置，有变化时谁处理

2、满足程序初始化读取配置，配置变化时通知外部变化

- `isProject`：false读取工作空间下配置；true读取工作空间-项目下的配置
- `rsCode`：配置资源的编码
- `user`：配置使用者

**返回**：自身，链式调用

#### `Run`

```csharp
void ISettingManager.Run()
```

运行配置管理器

#### `GetEnv`

```csharp
string? ISettingManager.GetEnv(in string name)
```

获取应用程序配置的环境变量值

备注：请在`Run`之后执行此方法

- `name`：环境变量名称

**返回**：配置值；若不存在返回null

---
