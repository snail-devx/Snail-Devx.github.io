---
layout: default
title: ElasticSearchModel
parent: DataModels
ancestor: Snail.Elastic
nav_order: 5
---

> 源码 `src/Snail.Elastic/DataModels/ElasticSearchModel.cs` · 1 个公开类型 / 9 个公开成员 · [返回包目录](../README.html)

---

## 类 `ElasticSearchModel`

> 命名空间 `Snail.Elastic.DataModels` · 定义于第 11 行

```csharp
public sealed class ElasticSearchModel : ISerializable
```

Elastic的Search实体
进行ES数据检索_SearchAPI时相关实体

### 属性

| 名称 | 签名 | 说明 |
| --- | --- | --- |
| `Souce` | `public string? Souce { set; get; }` | 返回结构是否需要_source值 |
| `Query` | `public ElasticQueryModel? Query { set; get; }` | 查询条件配置 |
| `PostFilter` | `public ElasticQueryModel? PostFilter { set; get; }` | 后置过滤条件 1、不会影响聚合数据范围 |
| `Sort` | `public List<ElasticSortModel>? Sort { set; get; }` | 排序配置 |
| `SearchAfter` | `public List<object>? SearchAfter { set; get; }` | 上一页的排序值，用于分页使用 |
| `From` | `public int? From { set; get; }` | 从第几条开始取数据 1、等效于老系统的StartIndex值； 2、有性能问题：不推荐使用，仅为了兼容老系统而存在；新系统使用`SearchAfter`替代 3、当传入了`SearchAfter`后，此值强制无效 |
| `Size` | `public int? Size { set; get; }` | 本次查询取多少条数据 |
| `Aggs` | `public ElasticAggContainer? Aggs { set; get; }` | 聚合统计配置 |

### 方法

#### `GetObjectData`

```csharp
void ISerializable.GetObjectData(SerializationInfo info, StreamingContext context)
```

JSON序列化

- `info`
- `context`

---
