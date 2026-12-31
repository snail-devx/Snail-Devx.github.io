---
layout: default
title: ElasticBulkResult
parent: DataModels
ancestor: Snail.Elastic
nav_order: 3
---

> 源码 `src/Snail.Elastic/DataModels/ElasticBulkResult.cs` · 4 个公开类型 / 18 个公开成员 · [返回包目录](../README.html)

---

## 类 `ElasticBulkResult`

> 命名空间 `Snail.Elastic.DataModels` · 定义于第 9 行

```csharp
public sealed class ElasticBulkResult
```

ElasticSearch索引批量请求操作结果

不用完全把结果属性整理出来，仅限实际需要的

### 属性

| 名称 | 签名 | 说明 |
| --- | --- | --- |
| `Took` | `public int Took { set; get; }` | 耗费时间 |
| `Errors` | `public bool Errors { set; get; }` | 是否发生错误 |
| `Items` | `public required List<BulkItemModel> Items { set; get; }` | 操作结果项目 |

---

## 类 `ElasticBulkResult.BulkItemModel`

> 命名空间 `Snail.Elastic.DataModels` · 定义于第 34 行

```csharp
public sealed class BulkItemModel
```

批量操作项实体

### 属性

| 名称 | 签名 | 说明 |
| --- | --- | --- |
| `Create` | `public BulkItemDetailModel? Create { set; get; }` | 创建索引操作结果 |
| `Index` | `public BulkItemDetailModel? Index { set; get; }` | 保存（创建/替换）索引操作结果 |
| `Update` | `public BulkItemDetailModel? Update { set; get; }` | 更新索引操作结果 |
| `Delete` | `public BulkItemDetailModel? Delete { set; get; } }` | 删除索引操作结果 |

---

## 类 `ElasticBulkResult.BulkItemDetailModel`

> 命名空间 `Snail.Elastic.DataModels` · 定义于第 60 行

```csharp
public sealed class BulkItemDetailModel
```

批量操作结果结果详细信息

### 属性

| 名称 | 签名 | 说明 |
| --- | --- | --- |
| `Id` | `public required string Id { set; get; }` | 数据主键Id |
| `Status` | `public int Status { set; get; }` | 操作状态 |
| `Result` | `public string? Result { set; get; }` | 操作结果 |
| `Error` | `public BulkItemDetailErrorModel? Error { set; get; }` | 发生错误时的详细信息 |
| `Index` | `public string Index { set; get; }` | 索引名 |
| `Type` | `public string Type { set; get; } */` | 操作类型 |

---

## 类 `ElasticBulkResult.BulkItemDetailErrorModel`

> 命名空间 `Snail.Elastic.DataModels` · 定义于第 101 行

```csharp
public sealed class BulkItemDetailErrorModel
```

发生错误的原因实体

### 属性

| 名称 | 签名 | 说明 |
| --- | --- | --- |
| `Type` | `public required string Type { set; get; }` | 错误类型 |
| `Reason` | `public required string Reason { set; get; }` | 错误原因 |
| `index_uuid` | `public string index_uuid { set; get; }` | 索引唯一Id |
| `shard` | `public string shard { set; get; }` | 分片 |
| `index` | `public string index { set; get; }*/ }` | 索引名 |

---
