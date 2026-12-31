---
layout: default
title: DIHelper
parent: "Dependency / Utils"
ancestor: Snail
nav_order: 1
---

> 源码 `src/Snail/Dependency/Utils/DIHelper.cs` · 1 个公开类型 / 1 个公开成员 · [返回包目录](../../README.html)

---

## 类 `DIHelper`

> 命名空间 `Snail.Dependency.Utils` · 定义于第 13 行

```csharp
public static class DIHelper
```

依赖注入助手类，做一下公共逻辑抽取

### 方法

#### `BuildFromXmlFile`

```csharp
public static IList<DIDescriptor>? BuildFromXmlFile(in string file, in string? keyPrefix, in LifetimeType defaultLifetime)
```

从XML文件构建【依赖注入】信息

1、读取xml的[/configuration/container/register] 节点作为依赖注册信息描述

2、从register、container分析name属性，拼接为Key值；若传入了`keyPrefix`，一并拼接，连接符为`STR_Separator`

3、从register的lifetime、from、to分析依赖注入的其他信息，其中from、to可以在[/configuration/aliases/add]下配置别名，方便重用

4、xml配置[/configuration/aliases/add]示例：<add key="别名" value="Type.FullName值" />

**说明 / 注意事项**

不太建议通过配置文件注册【依赖注入】信息；强烈推荐使用实现`IComponent`接口的标签和`AppScanAttribute`配合使用，完成自动type扫描注入

- `file`：xml文件全路径
- `keyPrefix`：依赖注入信息的`Key`前缀；无则不传入
- `defaultLifetime`：默认的生命周期类型

**返回**：分析出来的依赖注入信息集合

---
