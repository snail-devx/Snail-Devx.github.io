---
layout: default
title: ElasticBulkModel
parent: DataModels
ancestor: Snail.Elastic
nav_order: 2
---

> 源码 `src/Snail.Elastic/DataModels/ElasticBulkModel.cs` · 6 个公开类型 / 16 个公开成员 · [返回包目录](../README.html)

---

## 类 `ElasticBulkModel`

> 命名空间 `Snail.Elastic.DataModels` · 定义于第 9 行

```csharp
public abstract class ElasticBulkModel : ISerializable
```

ES批量索引操作基类

### 构造方法

| 名称 | 签名 | 说明 |
| --- | --- | --- |
| `ElasticBulkModel` | `public ElasticBulkModel(string action)` | 构造方法 |

**`ElasticBulkModel` 补充说明**

- `action`

### 属性

| 名称 | 签名 | 说明 |
| --- | --- | --- |
| `AddJSONValue` | `protected Action<Dictionary<string, string>>? AddJSONValue { init; get; }` | 例外的JSON序列化值操作 |
| `Id` | `public required string Id { init; get; }` | 要操作的索引主键Id；不可为空 |
| `Index` | `public string? Index { init; get; }` | 要操作的索引名 |
| `Routing` | `public string? Routing { init; get; }` | 要操作的索引路由 |

### 方法

#### `GetObjectData`

```csharp
void ISerializable.GetObjectData(SerializationInfo info, StreamingContext context)
```

序列化

- `info`
- `context`

---

## 类 `ElasticBulkCreateModel`

> 命名空间 `Snail.Elastic.DataModels` · 定义于第 90 行

```csharp
public sealed class ElasticBulkCreateModel : ElasticBulkModel, ISerializable
```

批量操作：创建索引

### 构造方法

| 名称 | 签名 | 说明 |
| --- | --- | --- |
| `ElasticBulkCreateModel` | `public ElasticBulkCreateModel() : base("create")` | 构造方法 |

---

## 类 `ElasticBulkSaveModel`

> 命名空间 `Snail.Elastic.DataModels` · 定义于第 103 行

```csharp
public sealed class ElasticBulkSaveModel : ElasticBulkModel, ISerializable
```

批量操作：保存（Index）搜索，创建一个新文档或者替换一个现有的文档

### 构造方法

| 名称 | 签名 | 说明 |
| --- | --- | --- |
| `ElasticBulkSaveModel` | `public ElasticBulkSaveModel() : base("index")` | 构造方法 |

---

## 类 `ElasticBulkUpdateModel`

> 命名空间 `Snail.Elastic.DataModels` · 定义于第 116 行

```csharp
public sealed class ElasticBulkUpdateModel : ElasticBulkModel, ISerializable
```

批量操作：更新索引

### 构造方法

| 名称 | 签名 | 说明 |
| --- | --- | --- |
| `ElasticBulkUpdateModel` | `public ElasticBulkUpdateModel() : base("update")` | 构造方法 |

### 属性

| 名称 | 签名 | 说明 |
| --- | --- | --- |
| `ConflictRetry` | `public int? ConflictRetry { init; get; }` | 版本冲突时的重试次数，默认不重试 |

---

## 类 `ElasticBulkDeleteModel`

> 命名空间 `Snail.Elastic.DataModels` · 定义于第 142 行

```csharp
public sealed class ElasticBulkDeleteModel : ElasticBulkModel, ISerializable
```

批量操作：创建索引

### 构造方法

| 名称 | 签名 | 说明 |
| --- | --- | --- |
| `ElasticBulkDeleteModel` | `public ElasticBulkDeleteModel() : base("delete")` | 构造方法 |

---

## 类 `ElasticBuildUpdateScriptModel`

> 命名空间 `Snail.Elastic.DataModels` · 定义于第 157 行

```csharp
public sealed class ElasticBuildUpdateScriptModel : ISerializable
```

批量操作：索引更新脚本实体
先仅支持id脚本所有

### 构造方法

| 名称 | 签名 | 说明 |
| --- | --- | --- |
| `ElasticBuildUpdateScriptModel` | `public ElasticBuildUpdateScriptModel(string id, object @params, bool jsonIgnoreScriptTag = false)` | 构造方法 |

**`ElasticBuildUpdateScriptModel` 补充说明**

- `id`：要执行的脚本Id；不能为null
- `params`：脚本更新时传入参数；不能为null
- `jsonIgnoreScriptTag`：Json序列化时，是否忽略外层的Script标签

### 属性

| 名称 | 签名 | 说明 |
| --- | --- | --- |
| `Id` | `public string Id { private init; get; }` | 要执行的脚本Id |
| `Params` | `public object Params { private init; get; }` | 脚本更新时传入参数 |
| `JsonIgnoreScriptTag` | `public bool JsonIgnoreScriptTag { private init; get; }` | Json序列化时，是否忽略外层的Script标签 为true时，序列化成{id,params} 为false时，序列化成{script:{id,params}} |

### 方法

#### `GetObjectData`

```csharp
void ISerializable.GetObjectData(SerializationInfo info, StreamingContext context)
```

序列化

- `info`
- `context`

---
