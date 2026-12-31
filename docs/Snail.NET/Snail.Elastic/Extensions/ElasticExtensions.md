---
layout: default
title: ElasticExtensions
parent: Extensions
ancestor: Snail.Elastic
nav_order: 1
---

> 源码 `src/Snail.Elastic/Extensions/ElasticExtensions.cs` · 1 个公开类型 / 9 个公开成员 · [返回包目录](../README.html)

---

## 类 `ElasticExtensions`

> 命名空间 `Snail.Elastic.Extensions` · 定义于第 10 行

```csharp
public static class ElasticExtensions
```

Elastic相关扩展

### 方法

#### `AsJson`

```csharp
public static string AsJson(this ElasticSearchModel search)
```

将ElasticSearch实体转成JSON字符串

- `search`

#### `IsSourceAny`

```csharp
public static bool IsSourceAny<Source>(this ElasticSearchResult<Source> ret) where Source : class
```

查询结构的Source是有值：hits.hits是否有值

- 类型参数 `Source`
- `ret`

#### `ToSource`

```csharp
public static IEnumerable<Source>? ToSource<Source>(this ElasticSearchResult<Source> ret) where Source : class
```

提取查询结果的Source数据

- 类型参数 `Source`
- `ret`

#### `Combine`

```csharp
public static ElasticQueryModel? Combine(this List<ElasticQueryModel> queries, DbMatchType matchType)
```

合并查询条件

- `queries`：要合并的queries数据
- `matchType`

**返回**：合并后的对象；传入`queries`空，则返回null

#### `Combine`

```csharp
public static ElasticQueryModel? Combine(this ElasticQueryModel[]? queries, DbMatchType matchType)
```

合并查询条件

- `queries`：要合并的queries数据
- `matchType`

**返回**：合并后的对象；传入`queries`空，则返回null

#### `Not`

```csharp
public static ElasticQueryModel Not(this ElasticQueryModel query)
```

针对当前查询条件取反

- `query`：要进行取反操作的查询条件
- 异常 `ArgumentNullException`：`query`为null时

#### `Optimize`

```csharp
public static ElasticQueryModel? Optimize(this ElasticQueryModel query)
```

进行查询条件优化

- `query`

#### `Optimize`

```csharp
public static ElasticQueryModel? Optimize(this ElasticBoolQueryModel? query)
```

Bool查询条件优化：减少bool符合查询嵌套层级

- `query`

#### `AddChildAgg`

```csharp
public static ElasticAggModel AddChildAgg(this ElasticAggModel agg, string childName, ElasticAggModel childAgg)
```

添加子聚合

- `agg`
- `childName`
- `childAgg`

**返回**：返回`agg`方便做链式调用

---
