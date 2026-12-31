---
layout: default
title: ElasticQueryModel
parent: DataModels
ancestor: Snail.Elastic
nav_order: 4
---

> 源码 `src/Snail.Elastic/DataModels/ElasticQueryModel.cs` · 14 个公开类型 / 72 个公开成员 · [返回包目录](../README.html)

---

## 类 `ElasticQueryModel`

> 命名空间 `Snail.Elastic.DataModels` · 定义于第 10 行

```csharp
public abstract class ElasticQueryModel
```

查询条件基类

### 属性

| 名称 | 签名 | 说明 |
| --- | --- | --- |
| `Name` | `public string? Name { set; get; }` | 查询名；不同查询类型下，构建JSON时自由定义 |

### 运算符

| 名称 | 签名 | 说明 |
| --- | --- | --- |
| `&(ElasticQueryModel?` | `public static ElasticQueryModel? operator &(ElasticQueryModel? query1, ElasticQueryModel? query2)` | and拼接两查询条件 |
| `|(ElasticQueryModel?` | `public static ElasticQueryModel? operator \|(ElasticQueryModel? query1, ElasticQueryModel? query2)` | or拼接两查询条件 |
| `!(ElasticQueryModel` | `public static ElasticQueryModel? operator !(ElasticQueryModel query)` | 查询条件取反 not |

**`&(ElasticQueryModel?` 补充说明**

- `query1`
- `query2`

**`|(ElasticQueryModel?` 补充说明**

- `query1`
- `query2`

**`!(ElasticQueryModel` 补充说明**

- `query`

---

## 类 `ElasticIdsQueryModel`

> 命名空间 `Snail.Elastic.DataModels` · 定义于第 75 行

```csharp
public sealed class ElasticIdsQueryModel : ElasticQueryModel, ISerializable
```

主键Ids查询

### 构造方法

| 名称 | 签名 | 说明 |
| --- | --- | --- |
| `ElasticIdsQueryModel` | `public ElasticIdsQueryModel(params string[] ids)` | 构造方法 |

**`ElasticIdsQueryModel` 补充说明**

- `ids`：要查询的主键Id集合
- 异常 `ArgumentNullException`：ids为空
- 异常 `ArgumentException`：ids存在空字符串

### 属性

| 名称 | 签名 | 说明 |
| --- | --- | --- |
| `Ids` | `public string[] Ids { private init; get; }` | 要查询的主键Id集合 |

### 方法

#### `GetObjectData`

```csharp
void ISerializable.GetObjectData(SerializationInfo info, StreamingContext context)
```

JSON序列化

- `info`
- `context`

---

## 类 `ElasticExistsQueryModel`

> 命名空间 `Snail.Elastic.DataModels` · 定义于第 123 行

```csharp
public sealed class ElasticExistsQueryModel : ElasticQueryModel, ISerializable
```

字段存在性查询

### 构造方法

| 名称 | 签名 | 说明 |
| --- | --- | --- |
| `ElasticExistsQueryModel` | `public ElasticExistsQueryModel(string field)` | 构造方法 |

**`ElasticExistsQueryModel` 补充说明**

- `field`：要判断存在性的字段

### 属性

| 名称 | 签名 | 说明 |
| --- | --- | --- |
| `Field` | `public string Field { private init; get; }` | 要判断存在性的字段 |

### 方法

#### `GetObjectData`

```csharp
void ISerializable.GetObjectData(SerializationInfo info, StreamingContext context)
```

JSON序列化

- `info`
- `context`

---

## 类 `ElasticBoolQueryModel`

> 命名空间 `Snail.Elastic.DataModels` · 定义于第 163 行

```csharp
public sealed class ElasticBoolQueryModel : ElasticQueryModel, ISerializable
```

布尔符合查询；把多个查询条件and、or条件组装起来

### 属性

| 名称 | 签名 | 说明 |
| --- | --- | --- |
| `Must` | `public ElasticQueryModel[]? Must { set; get; }` | 查询子句必须全部成立；对应SQL的AND查询 |
| `MustNot` | `public ElasticQueryModel[]? MustNot { set; get; }` | 查询子句都不成立；must的取反，但不影响计算score |
| `Filter` | `public ElasticQueryModel[]? Filter { set; get; }` | 查询子句必须全部成立；对应SQL的AND查询 和must一样，但不会影响计算score |
| `Should` | `public ElasticQueryModel[]? Should { set; get; }` | 查询子句只要有一个匹配；对应SQL的OR查询 |
| `MinimumShould` | `public string? MinimumShould { set; get; }` | Should 子句至少匹配几个 1、默认1； 2、内部自动转数值；可给百分比；尽可能传数值，避免出现不可预知错误 3、对应ES中“minimum_should_match” |

### 方法

#### `GetObjectData`

```csharp
void ISerializable.GetObjectData(SerializationInfo info, StreamingContext context)
```

JSON序列化

- `info`
- `context`

---

## 类 `ElasticRangeQueryModel`

> 命名空间 `Snail.Elastic.DataModels` · 定义于第 232 行

```csharp
public sealed class ElasticRangeQueryModel : ElasticQueryModel, ISerializable
```

区间查询：between查询
支持数值、日期区间

### 构造方法

| 名称 | 签名 | 说明 |
| --- | --- | --- |
| `ElasticRangeQueryModel` | `public ElasticRangeQueryModel(string field)` | 构造方法 |

**`ElasticRangeQueryModel` 补充说明**

- `field`：要查询的字段
- 异常 `ArgumentNullException`：字段为空时

### 属性

| 名称 | 签名 | 说明 |
| --- | --- | --- |
| `Field` | `public string Field { private init; get; }` | 要查询的字段。不能为空 |
| `GreaterThan` | `public string? GreaterThan { init; get; }` | 大于；若为数值和日期，es会自动转类型 |
| `GreaterEqual` | `public string? GreaterEqual { init; get; }` | 大于等于；若为数值和日期，es会自动转类型 |
| `LessThan` | `public string? LessThan { init; get; }` | 小于；若为数值和日期，es会自动转类型 |
| `LessEqual` | `public string? LessEqual { init; get; }` | 小于等于；若为数值和日期，es会自动转类型 |
| `Format` | `public string? Format { init; get; }` | 排序字段格式化 在日期字段排序时可指定，其他情况无效果 |
| `Boost` | `public float? Boost { init; get; }` | 用于降低或提高 查询相关性分数的浮点数。默认为1.0. |

### 方法

#### `GetObjectData`

```csharp
void ISerializable.GetObjectData(SerializationInfo info, StreamingContext context)
```

JSON序列化

- `info`
- `context`

---

## 类 `ElasticWildcardQueryModel`

> 命名空间 `Snail.Elastic.DataModels` · 定义于第 322 行

```csharp
public sealed class ElasticWildcardQueryModel : ElasticQueryModel, ISerializable
```

通配符查询，支持?、*通配符：类似like查询

### 构造方法

| 名称 | 签名 | 说明 |
| --- | --- | --- |
| `ElasticWildcardQueryModel` | `public ElasticWildcardQueryModel(string field, string value, bool? ignoreCase)` | 构造方法 |

**`ElasticWildcardQueryModel` 补充说明**

- `field`：要查询的字段
- `value`：要查询的正则表达式语法
- `ignoreCase`：是否忽略大小写
- 异常 `ArgumentNullException`：field或value为空时

### 属性

| 名称 | 签名 | 说明 |
| --- | --- | --- |
| `Field` | `public string Field { private init; get; }` | 要查询的字段。不能为空 |
| `Value` | `public string Value { private init; get; }` | 要查询的正则表达式语法 |
| `IgnoreCase` | `public bool? IgnoreCase { private init; get; }` | 是否忽略大小写 1、默认false 2、对应es的case_insensitive |
| `Boost` | `public float? Boost { init; get; }` | 用于降低或提高 查询相关性分数的浮点数。默认为1.0. |

### 方法

#### `GetObjectData`

```csharp
void ISerializable.GetObjectData(SerializationInfo info, StreamingContext context)
```

JSON序列化

- `info`
- `context`

---

## 类 `ElasticRegexpQueryModel`

> 命名空间 `Snail.Elastic.DataModels` · 定义于第 388 行

```csharp
public sealed class ElasticRegexpQueryModel : ElasticQueryModel, ISerializable
```

正则表达式匹配查询

### 构造方法

| 名称 | 签名 | 说明 |
| --- | --- | --- |
| `ElasticRegexpQueryModel` | `public ElasticRegexpQueryModel(String field, String value, Boolean? ignoreCase)` | 构造方法 |

**`ElasticRegexpQueryModel` 补充说明**

- `field`：要查询的字段
- `value`：要查询的正则表达式语法
- `ignoreCase`：是否忽略大小写
- 异常 `ArgumentNullException`：field或value为空时

### 属性

| 名称 | 签名 | 说明 |
| --- | --- | --- |
| `Field` | `public string Field { private init; get; }` | 要查询的字段。不能为空 |
| `Value` | `public string Value { private init; get; }` | 要查询的正则表达式语法 |
| `IgnoreCase` | `public bool? IgnoreCase { private init; get; }` | 是否忽略大小写 1、默认false 2、对应es的case_insensitive |

### 方法

#### `GetObjectData`

```csharp
void ISerializable.GetObjectData(SerializationInfo info, StreamingContext context)
```

JSON序列化

- `info`
- `context`

---

## 类 `ElasticTermQueryModel`

> 命名空间 `Snail.Elastic.DataModels` · 定义于第 447 行

```csharp
public sealed class ElasticTermQueryModel : ElasticQueryModel, ISerializable
```

精确等值查询：=查询

### 构造方法

| 名称 | 签名 | 说明 |
| --- | --- | --- |
| `ElasticTermQueryModel` | `public ElasticTermQueryModel(string field, string value)` | 构造方法 |
| `ElasticTermQueryModel` | `public ElasticTermQueryModel(string field, int value) : this(field, value.ToString())` | 构造方法 |

**`ElasticTermQueryModel` 补充说明**

- `field`：要查询的字段
- `value`：要查询值；若为数值和日期，es会自动转类型
- 异常 `ArgumentNullException`：field或value为空时

**`ElasticTermQueryModel` 补充说明**

- `field`：要查询的字段
- `value`：要查询值
- 异常 `ArgumentNullException`：field或value为空时

### 属性

| 名称 | 签名 | 说明 |
| --- | --- | --- |
| `Field` | `public string Field { private init; get; }` | 要查询的字段。不能为空 |
| `Value` | `public string Value { private init; get; }` | 要查询值 若为数值和日期，es会自动转类型 不能为空 |
| `Boost` | `public float? Boost { init; get; }` | 用于降低或提高 查询相关性分数的浮点数。默认为1.0. |
| `IgnoreCase` | `public bool? IgnoreCase { init; get; }` | 是否忽略大小写 1、默认false 2、对应es的case_insensitive |

### 方法

#### `GetObjectData`

```csharp
void ISerializable.GetObjectData(SerializationInfo info, StreamingContext context)
```

JSON序列化

- `info`
- `context`

---

## 类 `ElasticTermsQueryModel`

> 命名空间 `Snail.Elastic.DataModels` · 定义于第 536 行

```csharp
public sealed class ElasticTermsQueryModel : ElasticQueryModel, ISerializable
```

元素包含查询：in查询
暂不支持lookup

### 构造方法

| 名称 | 签名 | 说明 |
| --- | --- | --- |
| `ElasticTermsQueryModel` | `public ElasticTermsQueryModel(string field, params string[] terms)` | 构造方法 |
| `ElasticTermsQueryModel` | `public ElasticTermsQueryModel(string field, IEnumerable<string> terms) : this(field, terms.ToArray())` | 构造方法 |

**`ElasticTermsQueryModel` 补充说明**

- `field`：要查询的字段
- `terms`：要进行in查询匹配的元素
- 异常 `ArgumentNullException`：field为空时
- 异常 `ArgumentException`：terms为空，或存在空字符串元素时

**`ElasticTermsQueryModel` 补充说明**

- `field`：要查询的字段
- `terms`：要进行in查询匹配的元素

### 属性

| 名称 | 签名 | 说明 |
| --- | --- | --- |
| `Field` | `public string Field { private init; get; }` | 要查询的字段。不能为空 |
| `Terms` | `public string[] Terms { private init; get; }` | 要进行in查询匹配的元素 1、若为数值和日期，es会自动转类型 2、不能为空 |
| `Boost` | `public float? Boost { init; get; }` | 用于降低或提高 查询相关性分数的浮点数 默认为1.0 |

### 方法

#### `GetObjectData`

```csharp
void ISerializable.GetObjectData(SerializationInfo info, StreamingContext context)
```

JSON序列化

- `info`
- `context`

---

## 类 `ElasticTermsSetQueryModel`

> 命名空间 `Snail.Elastic.DataModels` · 定义于第 616 行

```csharp
public sealed class ElasticTermsSetQueryModel : ElasticQueryModel, ISerializable
```

元素至少包含查询：in查询升级版

### 构造方法

| 名称 | 签名 | 说明 |
| --- | --- | --- |
| `ElasticTermsSetQueryModel` | `public ElasticTermsSetQueryModel(string field, string[] terms, string minimumField) : this(field, terms)` | 构造方法 |
| `ElasticTermsSetQueryModel` | `public ElasticTermsSetQueryModel(string field, string[] terms, int minimumCount) : this(field, terms)` | 构造方法 |

**`ElasticTermsSetQueryModel` 补充说明**

- `field`：字段
- `terms`：要进行in查询匹配的元素
- `minimumField`：最小匹配数量字段；当前索引中存在的字段名称，取其值作为最小匹配数量值
- 异常 `ArgumentNullException`：minimumField为空

**`ElasticTermsSetQueryModel` 补充说明**

- `field`：字段名
- `terms`：in匹配数据数组
- `minimumCount`：最小匹配个数值；必须大于1；否则没有意义
- 异常 `ArgumentException`：minimumCount不大于1时

### 属性

| 名称 | 签名 | 说明 |
| --- | --- | --- |
| `Field` | `public string Field { private init; get; }` | 要查询的字段。不能为空 |
| `Terms` | `public string[] Terms { private init; get; }` | 要进行in查询匹配的元素 1、若为数值和日期，es会自动转类型 2、不能为空 |
| `MinimumField` | `public string? MinimumField { private init; get; }` | 最小匹配数量字段 1、当前索引中存在的字段名称，取其值作为最小匹配数量值 2、对应es中“minimum_should_match_field” |
| `MinimumCount` | `public int? MinimumCount { private init; get; }` | 最小匹配个数值 1、最小匹配个数值；必须大于1；否则没有意义 2、对应ES中“minimum_should_match_script”，自动生成固定值脚本；后续放开动态计算脚本 |

**`MinimumField` 补充说明**

**说明 / 注意事项**

和`MinimumCount`二选一

**`MinimumCount` 补充说明**

**说明 / 注意事项**

和`MinimumField`二选一

### 方法

#### `GetObjectData`

```csharp
void ISerializable.GetObjectData(SerializationInfo info, StreamingContext context)
```

JSON序列化

- `info`
- `context`

---

## 类 `ElasticNestedQueryModel`

> 命名空间 `Snail.Elastic.DataModels` · 定义于第 728 行

```csharp
public sealed class ElasticNestedQueryModel : ElasticQueryModel, ISerializable
```

嵌套nested查询

### 构造方法

| 名称 | 签名 | 说明 |
| --- | --- | --- |
| `ElasticNestedQueryModel` | `public ElasticNestedQueryModel(string path, ElasticQueryModel query)` | 构造方法 |

**`ElasticNestedQueryModel` 补充说明**

- `path`：要查询的nested字段路径
- `query`：nested字段中对象查询条件
- 异常 `ArgumentNullException`：path或query为空时

### 属性

| 名称 | 签名 | 说明 |
| --- | --- | --- |
| `Path` | `public string Path { private init; get; }` | 要查询的nested字段路径 |
| `Query` | `public ElasticQueryModel Query { internal set; get; }` | nested字段中对象查询条件 1、字段需要加上【`Path`.】 |
| `ScoreMode` | `public string? ScoreMode { init; get; }` | nested匹配字段得分计算模式 1、取值范围： - avg（默认）使用所有匹配子对象的平均相关性得分。 - max 使用所有匹配子对象的最高相关性分数。 - min 使用所有匹配子对象的最低相关性分数。 - none 不要使用匹配子对象的相关性分数。该查询为父文档分配一个分数0。 - sum 将所有匹配的子对象的相关性分数加在一起。 2、对应ES中“score_mode” |
| `IgnoreUnmapped` | `public bool? IgnoreUnmapped { init; get; }` | 是否忽略Path为匹配的数据 1、false时，若path在文档中不存在，则会报错；true时，忽略错误 2、对应ES中“ignore_unmapped” |

### 方法

#### `GetObjectData`

```csharp
void ISerializable.GetObjectData(SerializationInfo info, StreamingContext context)
```

JSON序列化

- `info`
- `context`

---

## 类 `ElasticHasChildQueryModel`

> 命名空间 `Snail.Elastic.DataModels` · 定义于第 811 行

```csharp
public sealed class ElasticHasChildQueryModel : ElasticQueryModel, ISerializable
```

join字段的：has_child是否有子数据查询

### 构造方法

| 名称 | 签名 | 说明 |
| --- | --- | --- |
| `ElasticHasChildQueryModel` | `public ElasticHasChildQueryModel(string type, ElasticQueryModel query)` | 构造方法 |

**`ElasticHasChildQueryModel` 补充说明**

- `type`：子数据关系类型：joins.name值
- `query`：子数据查询条件

### 属性

| 名称 | 签名 | 说明 |
| --- | --- | --- |
| `Type` | `public string Type { private init; get; }` | 子数据关系类型：joins.name值 |
| `Query` | `public ElasticQueryModel Query { private init; get; }` | 子数据查询条件 |
| `ScoreMode` | `public string? ScoreMode { init; get; }` | nested匹配字段得分计算模式 1、取值范围： - avg（默认）使用所有匹配子对象的平均相关性得分。 - max 使用所有匹配子对象的最高相关性分数。 - min 使用所有匹配子对象的最低相关性分数。 - none 不要使用匹配子对象的相关性分数。该查询为父文档分配一个分数0。 - sum 将所有匹配的子对象的相关性分数加在一起。 2、对应ES中“score_mode” |
| `IgnoreUnmapped` | `public bool? IgnoreUnmapped { init; get; }` | 是否忽略Path为匹配的数据 1、false时，若path在文档中不存在，则会报错；true时，忽略错误 2、对应ES中“ignore_unmapped” |
| `MaxChildren` | `public int? MaxChildren { init; get; }` | 父包含的子文档个数最大值 1、超过此值父级文档则会从搜索结果中排除 2、对应ES的“max_children” |
| `MinChildren` | `public int? MinChildren { init; get; }` | 父包含的子文档个数最小值 1、小于此值父级文档则会从搜索结果中排除 2、对应ES的“min_children” |

### 方法

#### `GetObjectData`

```csharp
void ISerializable.GetObjectData(SerializationInfo info, StreamingContext context)
```

JSON序列化

- `info`
- `context`

---

## 类 `ElasticMatchAllQueryModel`

> 命名空间 `Snail.Elastic.DataModels` · 定义于第 899 行

```csharp
public sealed class ElasticMatchAllQueryModel : ElasticQueryModel, ISerializable
```

匹配所有查询：恒true查询条件

### 方法

#### `GetObjectData`

```csharp
void ISerializable.GetObjectData(SerializationInfo info, StreamingContext context)
```

JSON序列化

- `info`
- `context`

---

## 类 `ElasticMathNoneQueryModel`

> 命名空间 `Snail.Elastic.DataModels` · 定义于第 926 行

```csharp
public sealed class ElasticMathNoneQueryModel : ElasticQueryModel, ISerializable
```

不匹配任何数据查询

1、恒false查询条件

2、组装查询条件时，强制Name值为null

### 方法

#### `GetObjectData`

```csharp
void ISerializable.GetObjectData(SerializationInfo info, StreamingContext context)
```

JSON序列化

- `info`
- `context`

---
