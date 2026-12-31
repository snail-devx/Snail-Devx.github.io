---
layout: default
title: ElasticSearchResult
parent: DataModels
ancestor: Snail.Elastic
nav_order: 6
---

> 源码 `src/Snail.Elastic/DataModels/ElasticSearchResult.cs` · 4 个公开类型 / 17 个公开成员 · [返回包目录](../README.html)

---

## 类 `ElasticSearchResult`

> 命名空间 `Snail.Elastic.DataModels` · 定义于第 11 行

```csharp
public sealed class ElasticSearchResult<SourceModel> where SourceModel : class
```

ElasticSearch数据搜索结果

不用完全把结果属性整理出来，仅限实际需要的

- 类型参数 `SourceModel`：索引数据的Source实体类型

### 属性

| 名称 | 签名 | 说明 |
| --- | --- | --- |
| `Took` | `public int Took { set; get; }` | 搜索花费时长 |
| `Timedout` | `public bool Timedout { set; get; }` | 搜索是否超时 |
| `Hits` | `public ElasticSearchHitsModel? Hits { set; get; }` | 搜索结果数据 |
| `Aggregations` | `public JObject? Aggregations { set; get; }` | 聚合查询结果 这个内部结构不统一，这里不做统一格式要求 |

---

## 类 `ElasticSearchResult.ElasticSearchHitsModel`

> 命名空间 `Snail.Elastic.DataModels` · 定义于第 44 行

```csharp
public sealed class ElasticSearchHitsModel
```

数据搜索命中数据结果集

### 属性

| 名称 | 签名 | 说明 |
| --- | --- | --- |
| `Total` | `public ElasticSearchTotalModel Total { set; get; } */` | 搜索结果数据条数 符合查询条件的所有数据条数，排除分页影响 |
| `MaxScore` | `public double? MaxScore { set; get; }` | 命中数据的最大分数 |
| `Hits` | `public List<ElasticSearchHitModel>? Hits { set; get; } }` | 命中数据集合 |

---

## 类 `ElasticSearchResult.ElasticSearchTotalModel`

> 命名空间 `Snail.Elastic.DataModels` · 定义于第 72 行

```csharp
public sealed class ElasticSearchTotalModel
```

数据搜索结果合计实体

### 属性

| 名称 | 签名 | 说明 |
| --- | --- | --- |
| `Value` | `public long Value { set; get; }` |  |
| `Relation` | `public string? Relation { set; get; } }` |  |

---

## 类 `ElasticSearchResult.ElasticSearchHitModel`

> 命名空间 `Snail.Elastic.DataModels` · 定义于第 90 行

```csharp
public sealed class ElasticSearchHitModel
```

数据搜索命中的单条数据信息实体

### 属性

| 名称 | 签名 | 说明 |
| --- | --- | --- |
| `Type` | `public String Type { set; get; } */` | 操作类型 |
| `Index` | `public required string Index { set; get; }` | 索引名 |
| `Id` | `public required string Id { set; get; }` | 数据Id |
| `Score` | `public double? Score { set; get; }` | 数据得分 |
| `Routing` | `public string? Routing { set; get; }` | 数据路由 |
| `Source` | `public SourceModel? Source { set; get; }` | 构建索引时的源数据 |
| `Sort` | `public List<object>? Sort { set; get; }` | 数据排序值：用于进行search_after查询使用 |
| `MatchedQueries` | `public List<string>? MatchedQueries { set; get; } }` | 数据命中的Name查询条件集合 |

---
