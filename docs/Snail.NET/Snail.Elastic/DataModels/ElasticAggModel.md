---
layout: default
title: ElasticAggModel
parent: DataModels
ancestor: Snail.Elastic
nav_order: 1
---

> 源码 `src/Snail.Elastic/DataModels/ElasticAggModel.cs` · 14 个公开类型 / 41 个公开成员 · [返回包目录](../README.html)

---

## 类 `ElasticAggContainer`

> 命名空间 `Snail.Elastic.DataModels` · 定义于第 10 行

```csharp
public sealed class ElasticAggContainer : ISerializable
```

集合操作容器

### 属性

| 名称 | 签名 | 说明 |
| --- | --- | --- |
| `this[]` | `public ElasticAggModel? this[string aggName]` | 获取或者设置指定的聚合操作配置 1、设置值时，若已存在相同name聚合操作，则覆盖 2、获取值时，若不存在，返回null 3、外部注意多线程影响 |

**`this[]` 补充说明**

- `aggName`：聚合操作名称，不能为空，不能包含“[ ] >”

### 方法

#### `Any`

```csharp
public bool Any() => _aggs.Count != 0
```

是否有聚合数据

#### `Combine`

```csharp
public void Combine(ElasticAggContainer container)
```

合并传入容器的聚合操作到当前对象；若存在key相等的则覆盖掉

- `container`

#### `ForEach`

```csharp
public void ForEach(Func<ElasticAggModel, bool> earch)
```

遍历聚合信息

- `earch`：若委托返回false，则跳出循环

#### `GetObjectData`

```csharp
void ISerializable.GetObjectData(SerializationInfo info, StreamingContext context)
```

JSON序列化

- `info`
- `context`

---

## 类 `ElasticAggModel`

> 命名空间 `Snail.Elastic.DataModels` · 定义于第 108 行

```csharp
public abstract class ElasticAggModel
```

聚合操作基类

### 属性

| 名称 | 签名 | 说明 |
| --- | --- | --- |
| `Aggs` | `public ElasticAggContainer? Aggs { set; get; } }` | 子的聚合操作配置 |

---

## 类 `ElasticFilterAggModel`

> 命名空间 `Snail.Elastic.DataModels` · 定义于第 120 行

```csharp
public sealed class ElasticFilterAggModel : ElasticAggModel, ISerializable
```

Filter过滤聚合

### 构造方法

| 名称 | 签名 | 说明 |
| --- | --- | --- |
| `ElasticFilterAggModel` | `public ElasticFilterAggModel(ElasticQueryModel filter)` | 构造方法 |

**`ElasticFilterAggModel` 补充说明**

- `filter`：过滤条件，不能为null

### 属性

| 名称 | 签名 | 说明 |
| --- | --- | --- |
| `Filter` | `public ElasticQueryModel Filter { private init; get; }` | 过滤查询条件 |

### 方法

#### `GetObjectData`

```csharp
void ISerializable.GetObjectData(SerializationInfo info, StreamingContext context)
```

JSON序列化

- `info`
- `context`

---

## 类 `ElasticTermsAggModel`

> 命名空间 `Snail.Elastic.DataModels` · 定义于第 161 行

```csharp
public sealed class ElasticTermsAggModel : ElasticAggModel, ISerializable
```

分组聚合；按照指定字段值做分组集合

### 构造方法

| 名称 | 签名 | 说明 |
| --- | --- | --- |
| `ElasticTermsAggModel` | `public ElasticTermsAggModel(string field, int? size = null, bool? isAsc = null, string? missing = null)` | 构造方法 |

**`ElasticTermsAggModel` 补充说明**

- `field`：用于分组的字段
- `size`：统计后要返回的统计结果数量（即分组数），默认10。最大值65536
- `isAsc`：统计结果是否升序;true升序，false降序
- `missing`：用于指定某些文档无此字段时的默认值

### 属性

| 名称 | 签名 | 说明 |
| --- | --- | --- |
| `Field` | `public string Field { private init; get; }` | 用于分组的字段 |
| `Size` | `public int? Size { private init; get; }` | 统计后要返回的统计结果数量（即分组数），默认10。最大值65536 |
| `IsAsc` | `public bool? IsAsc { set; get; }` | 统计结果是否升序 1、默认文档数量降序 2、“_count”=分组下文档数量,"_key"=分组字段值 |
| `Missing` | `public string? Missing { set; get; }` | 用于指定某些文档无统计字段时的默认值 |

### 方法

#### `GetObjectData`

```csharp
void ISerializable.GetObjectData(SerializationInfo info, StreamingContext context)
```

JSON序列化

- `info`
- `context`

---

## 类 `ElasticMultiTermsAggModel`

> 命名空间 `Snail.Elastic.DataModels` · 定义于第 242 行

```csharp
public sealed class ElasticMultiTermsAggModel : ElasticAggModel, ISerializable
```

多字段分组聚合
1、按照指定的多个字段做排列

### 构造方法

| 名称 | 签名 | 说明 |
| --- | --- | --- |
| `ElasticMultiTermsAggModel` | `public ElasticMultiTermsAggModel(int? size = null)` | 构造方法 |

**`ElasticMultiTermsAggModel` 补充说明**

- `size`：统计后要返回的统计结果数量（即分组数），默认10。最大值65536

### 方法

#### `AddField`

```csharp
public ElasticMultiTermsAggModel AddField(string fieldName, string? missing = null)
```

添加聚合字段

- `fieldName`：字段名
- `missing`：用于指定某些文档无此字段时的默认值

**返回**：返回自身，做链式调用

#### `GetObjectData`

```csharp
void ISerializable.GetObjectData(SerializationInfo info, StreamingContext context)
```

JSON序列化

- `info`
- `context`

---

## 类 `ElasticNestedAggModel`

> 命名空间 `Snail.Elastic.DataModels` · 定义于第 312 行

```csharp
public sealed class ElasticNestedAggModel : ElasticAggModel, ISerializable
```

Nested聚合：将上下文跳转到指定Nested字段下做聚合操作

### 构造方法

| 名称 | 签名 | 说明 |
| --- | --- | --- |
| `ElasticNestedAggModel` | `public ElasticNestedAggModel(string path)` | 构造方法 |

**`ElasticNestedAggModel` 补充说明**

- `path`：Nested字段路径；不能为空

### 属性

| 名称 | 签名 | 说明 |
| --- | --- | --- |
| `Path` | `public string Path { private init; get; }` | Nested字段路径 |

### 方法

#### `GetObjectData`

```csharp
void ISerializable.GetObjectData(SerializationInfo info, StreamingContext context)
```

JSON序列化

- `info`
- `context`

---

## 类 `ElasticReverseNestedAggModel`

> 命名空间 `Snail.Elastic.DataModels` · 定义于第 352 行

```csharp
public sealed class ElasticReverseNestedAggModel : ElasticAggModel, ISerializable
```

ReverseNested聚合：将上下文跳转到指定的Path路径下；可直接跳转到根文档

### 构造方法

| 名称 | 签名 | 说明 |
| --- | --- | --- |
| `ElasticReverseNestedAggModel` | `public ElasticReverseNestedAggModel(string? path)` | 构造方法 |

**`ElasticReverseNestedAggModel` 补充说明**

- `path`：跳转的文档路径；为null表示跳转到根文档

### 属性

| 名称 | 签名 | 说明 |
| --- | --- | --- |
| `Path` | `public string? Path { private init; get; }` | 跳转的文档路径 |

### 方法

#### `GetObjectData`

```csharp
void ISerializable.GetObjectData(SerializationInfo info, StreamingContext context)
```

JSON序列化

- `info`
- `context`

---

## 类 `ElasticArithmeticAggModel`

> 命名空间 `Snail.Elastic.DataModels` · 定义于第 393 行

```csharp
public abstract class ElasticArithmeticAggModel : ElasticAggModel, ISerializable
```

数据统计相关聚合；由子类指定具体是sum、avg、、、

### 构造方法

| 名称 | 签名 | 说明 |
| --- | --- | --- |
| `ElasticArithmeticAggModel` | `protected ElasticArithmeticAggModel(string arithmetic, string field, string? missing = null)` | 构造方法 |

**`ElasticArithmeticAggModel` 补充说明**

- `arithmetic`：算数运算符：sum求和、avg求平均值、、
- `field`：数据字段
- `missing`：用于指定某些文档无统计字段时的默认值

### 属性

| 名称 | 签名 | 说明 |
| --- | --- | --- |
| `Arithmetic` | `public string Arithmetic { private init; get; }` | 算数运算符：sum求和、avg求平均值、、 |
| `Field` | `public string Field { private init; get; }` | 数据字段 |
| `Missing` | `public string? Missing { set; get; }` | 用于指定某些文档无统计字段时的默认值 |

### 方法

#### `GetObjectData`

```csharp
void ISerializable.GetObjectData(SerializationInfo info, StreamingContext context)
```

JSON序列化

- `info`
- `context`

---

## 类 `ElasticSumAggModel`

> 命名空间 `Snail.Elastic.DataModels` · 定义于第 453 行

```csharp
public sealed class ElasticSumAggModel : ElasticArithmeticAggModel
```

数值字段求和聚合

### 构造方法

| 名称 | 签名 | 说明 |
| --- | --- | --- |
| `ElasticSumAggModel` | `public ElasticSumAggModel(string field, string? missing = null) : base("sum", field, missing)` | 构造方法 |

**`ElasticSumAggModel` 补充说明**

- `field`：数据字段；不可为空
- `missing`：用于指定某些文档无统计字段时的默认值

---

## 类 `ElasticAvgAggModel`

> 命名空间 `Snail.Elastic.DataModels` · 定义于第 470 行

```csharp
public sealed class ElasticAvgAggModel : ElasticArithmeticAggModel
```

数值字段求平均值聚合

### 构造方法

| 名称 | 签名 | 说明 |
| --- | --- | --- |
| `ElasticAvgAggModel` | `public ElasticAvgAggModel(string field, string? missing = null) : base("avg", field, missing)` | 构造方法 |

**`ElasticAvgAggModel` 补充说明**

- `field`：数据字段；不可为空
- `missing`：用于指定某些文档无统计字段时的默认值

---

## 类 `ElasticMaxAggModel`

> 命名空间 `Snail.Elastic.DataModels` · 定义于第 487 行

```csharp
public sealed class ElasticMaxAggModel : ElasticArithmeticAggModel
```

数值字段最大值聚合

### 构造方法

| 名称 | 签名 | 说明 |
| --- | --- | --- |
| `ElasticMaxAggModel` | `public ElasticMaxAggModel(string field, string? missing = null) : base("max", field, missing)` | 构造方法 |

**`ElasticMaxAggModel` 补充说明**

- `field`：数据字段；不可为空
- `missing`：用于指定某些文档无统计字段时的默认值

---

## 类 `ElasticMinAggModel`

> 命名空间 `Snail.Elastic.DataModels` · 定义于第 504 行

```csharp
public sealed class ElasticMinAggModel : ElasticArithmeticAggModel
```

数值字段最小值聚合

### 构造方法

| 名称 | 签名 | 说明 |
| --- | --- | --- |
| `ElasticMinAggModel` | `public ElasticMinAggModel(string field, string? missing = null) : base("min", field, missing)` | 构造方法 |

**`ElasticMinAggModel` 补充说明**

- `field`：数据字段；不可为空
- `missing`：用于指定某些文档无统计字段时的默认值

---

## 类 `ElasticMetricScriptAggModel`

> 命名空间 `Snail.Elastic.DataModels` · 定义于第 522 行

```csharp
public sealed class ElasticMetricScriptAggModel : ElasticAggModel, ISerializable
```

数值的脚本聚合

### 构造方法

| 名称 | 签名 | 说明 |
| --- | --- | --- |
| `ElasticMetricScriptAggModel` | `public ElasticMetricScriptAggModel()` | 默认构造方法 |
| `ElasticMetricScriptAggModel` | `public ElasticMetricScriptAggModel(ScriptModel init, ScriptModel map, ScriptModel combine, ScriptModel reduce)` | 构造方法 |

**`ElasticMetricScriptAggModel` 补充说明**

- `init`：init阶段脚本
- `map`：map阶段脚本
- `combine`：combine阶段脚本
- `reduce`：reduce阶段脚本

### 属性

| 名称 | 签名 | 说明 |
| --- | --- | --- |
| `Params` | `public Dictionary<string, object>? Params { init; get; }` | 全局的脚本参数 |
| `InitScript` | `public required ScriptModel InitScript { init; get; }` | init阶段脚本 |
| `MapScript` | `public required ScriptModel MapScript { init; get; }` | map阶段脚本 |
| `CombineScript` | `public required ScriptModel CombineScript { init; get; }` | combine阶段脚本 |
| `ReduceScript` | `public required ScriptModel ReduceScript { init; get; }` | reduce阶段脚本 |

### 方法

#### `GetObjectData`

```csharp
void ISerializable.GetObjectData(SerializationInfo info, StreamingContext context)
```

JSON序列化

- `info`
- `context`

---

## 记录 `ElasticMetricScriptAggModel.ScriptModel`

> 命名空间 `Snail.Elastic.DataModels` · 定义于第 625 行

```csharp
public record ScriptModel(string Id, Dictionary<string, object>? Params = null)
```

脚本配置信息

- `Id`：脚本Id
- `Params`：脚本参数，仅针对当前脚本生效

---
