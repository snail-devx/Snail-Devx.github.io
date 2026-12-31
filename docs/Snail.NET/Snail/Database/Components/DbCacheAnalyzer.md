---
layout: default
title: DbCacheAnalyzer
parent: "Database / Components"
ancestor: Snail
nav_order: 1
---

> 源码 `src/Snail/Database/Components/DbCacheAnalyzer.cs` · 1 个公开类型 / 4 个公开成员 · [返回包目录](../../README.html)

---

## 类 `DbCacheAnalyzer`

> 命名空间 `Snail.Database.Components` · 定义于第 9 行

```csharp
public class DbCacheAnalyzer : IDbCacheAnalyzer
```

数据缓存分析

### 字段

| 名称 | 签名 | 说明 |
| --- | --- | --- |
| `DEFAULT` | `public static readonly IDbCacheAnalyzer DEFAULT = new DbCacheAnalyzer()` | 默认实例 |

### 方法

#### `GetMasterKey`

```csharp
string IDbCacheAnalyzer.GetMasterKey<DbModel>(IDbModelProxy proxy, string? masterKey)
```

获取主缓存Key

1、在Hash缓存时使用

- 类型参数 `DbModel`
- `proxy`
- `masterKey`：特性标签指定的`MasterKey`值

#### `GetDataKey`

```csharp
string IDbCacheAnalyzer.GetDataKey<DbModel>(IDbModelProxy proxy, DbModel model, string? dataKeyPrefix)
```

获取数据key

- 类型参数 `DbModel`
- `proxy`
- `model`：数据实体实例
- `dataKeyPrefix`：特性标签指定的`DataKeyPrefix`值

#### `GetDataKey`

```csharp
string IDbCacheAnalyzer.GetDataKey<DbModel, IdType>(IDbModelProxy proxy, IdType id, string? dataKeyPrefix)
```

获取数据key

- 类型参数 `DbModel`
- 类型参数 `IdType`
- `proxy`
- `id`：数据主键id
- `dataKeyPrefix`：特性标签指定的`DataKeyPrefix`值

---
