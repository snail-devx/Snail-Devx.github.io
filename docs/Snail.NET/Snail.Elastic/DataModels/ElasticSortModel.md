---
layout: default
title: ElasticSortModel
parent: DataModels
ancestor: Snail.Elastic
nav_order: 7
---

> 源码 `src/Snail.Elastic/DataModels/ElasticSortModel.cs` · 3 个公开类型 / 14 个公开成员 · [返回包目录](../README.html)

---

## 类 `ElasticSortModel`

> 命名空间 `Snail.Elastic.DataModels` · 定义于第 10 行

```csharp
public class ElasticSortModel : ISerializable
```

排序实体

### 构造方法

| 名称 | 签名 | 说明 |
| --- | --- | --- |
| `ElasticSortModel` | `public ElasticSortModel(string fieldName, bool isAsc)` | 构造方法 |

**`ElasticSortModel` 补充说明**

- `fieldName`：排序字段名
- `isAsc`：是否升序

### 属性

| 名称 | 签名 | 说明 |
| --- | --- | --- |
| `FieldName` | `public string FieldName { private init; get; }` | 排序的字段名 |
| `Order` | `public string Order { private init; get; }` | 排序的模式，升序还是降序 1、asc：升序 2、desc：降序 |
| `Format` | `public string? Format { init; get; }` | 排序字段格式化 在日期字段排序时可指定，其他情况无效果 |
| `Mode` | `public string? Mode { init; get; }` | 排序模式 1、在排序字段为array或者多值时生效；无特殊需求null即可；避免传错导致不可用 2、可选值： - min（最小值） - max（最大值） - sum（最小值，仅数值字段生效） - avg（平均值，仅数值字段） - median（中位数，仅数值字段） |

### 方法

#### `GetObjectData`

```csharp
void ISerializable.GetObjectData(SerializationInfo info, StreamingContext context)
```

JSON序列化

- `info`
- `context`

---

## 类 `ElasticNestedSortModel`

> 命名空间 `Snail.Elastic.DataModels` · 定义于第 80 行

```csharp
public sealed class ElasticNestedSortModel : ElasticSortModel, ISerializable
```

Nested字段排序
暂时只支持一级，后续看情况做多级支撑

### 构造方法

| 名称 | 签名 | 说明 |
| --- | --- | --- |
| `ElasticNestedSortModel` | `public ElasticNestedSortModel(string fieldName, bool isAsc, ElasticNestedSortFieldModel nested) : base(fieldName, isAsc)` | 构造方法 |

**`ElasticNestedSortModel` 补充说明**

- `fieldName`：排序字段名；需要的是Nested字段全路径
- `isAsc`：是否升序
- `nested`：nested字段信息；不能为null

### 属性

| 名称 | 签名 | 说明 |
| --- | --- | --- |
| `Nested` | `public ElasticNestedSortFieldModel Nested { set; get; }` | Nested字段排序配置 |

### 方法

#### `GetObjectData`

```csharp
void ISerializable.GetObjectData(SerializationInfo info, StreamingContext context)
```

JSON序列化

- `info`
- `context`

---

## 类 `ElasticNestedSortFieldModel`

> 命名空间 `Snail.Elastic.DataModels` · 定义于第 126 行

```csharp
public sealed class ElasticNestedSortFieldModel : ISerializable
```

Nested字段排序排序的Nested字段实体

### 属性

| 名称 | 签名 | 说明 |
| --- | --- | --- |
| `Path` | `public required string Path { init; get; }` | nested字段路径 |
| `MaxChildren` | `public int? MaxChildren { init; get; }` | 最大用作计算排序的子文档数量。默认不限制；若子文档数量过多，对性能有影响 1、对应ES的“max_children” |
| `Filter` | `public required ElasticQueryModel Filter { init; get; }` | 子文档字段排序过滤条件 |
| `Nested` | `public ElasticNestedSortFieldModel? Nested { init; get; }` | 下级内嵌子文档做排序时的配置，也是配置 path、filter、max_children、nested（可无限往下循环） |

### 方法

#### `GetObjectData`

```csharp
void ISerializable.GetObjectData(SerializationInfo info, StreamingContext context)
```

JSON序列化

- `info`
- `context`

---
