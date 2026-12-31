---
layout: default
title: ElasticFilterBuilder
parent: Components
ancestor: Snail.Elastic
nav_order: 2
---

> 源码 `src/Snail.Elastic/Components/ElasticFilterBuilder.cs` · 1 个公开类型 / 11 个公开成员 · [返回包目录](../README.html)

---

## 类 `ElasticFilterBuilder`

> 命名空间 `Snail.Elastic.Components` · 定义于第 18 行

```csharp
public class ElasticFilterBuilder<DbModel> where DbModel : class
```

Elastic过滤条件构建器

- 类型参数 `DbModel`：数据库实体；需被`DbTableAttribute`特性标记

### 构造方法

| 名称 | 签名 | 说明 |
| --- | --- | --- |
| `ElasticFilterBuilder` | `public ElasticFilterBuilder(DbFilterFormatter? formatter)` | 默认无参构造方法 |

### 字段

| 名称 | 签名 | 说明 |
| --- | --- | --- |
| `Default` | `public static readonly ElasticFilterBuilder<DbModel> Default = new ElasticFilterBuilder<DbModel>(formatter: null)` | 默认的筛选条件过滤器 |
| `Proxy` | `protected static readonly DbModelProxy Proxy = DbModelProxy.GetProxy<DbModel>()` | 数据实体代理类 |
| `Formatter` | `protected readonly DbFilterFormatter Formatter` | 过滤条件格式化器 |

### 方法

#### `BuildFilter`

```csharp
public ElasticQueryModel BuildFilter(IList<Expression<Func<DbModel, bool>>> filters)
```

构建过滤条件；不允许子类new覆盖

- `filters`

#### `StartBuildFilter`

```csharp
protected virtual ElasticQueryModel StartBuildFilter(Expression express)
```

开始构建过滤条件

- `express`

#### `BuildCompareFilter`

```csharp
protected virtual ElasticQueryModel BuildCompareFilter(BinaryExpression binary)
```

构建比较类型过滤条件：== != > >= < <=，或者"".contains，[].Contains

- `binary`
- 异常 `NotSupportedException`

#### `BuildAndOrFilter`

```csharp
protected virtual ElasticQueryModel BuildAndOrFilter(BinaryExpression binary, DbMatchType matchType)
```

构建And、Or过滤条件：&& ||

- `binary`
- `matchType`

#### `BuildMemberCompareFilter`

```csharp
protected virtual ElasticQueryModel BuildMemberCompareFilter(MemberExpression leftMember, ExpressionType compareType, ConstantExpression rightConst)
```

构建成员节点的比较过滤条件
item.Name==null

- `leftMember`：左侧成员节点
- `compareType`：比较类型 = != > >= < <=
- `rightConst`：右侧常量节点 null 1、“1”

#### `BuildMemberLikeFilter`

```csharp
protected virtual ElasticQueryModel BuildMemberLikeFilter(MemberExpression member, MethodCallExpression methodExpress, bool isTrue)
```

构建成员的like查询过滤条件
item.Name.StartsWith("")
item.Name.EndsWith("")
item.Name.Contains("")

- `member`：哪个成员调用的，如Item.Name
- `methodExpress`：调用文本搜索的表达式，如item.Name.Contains
- `isTrue`：方法调用是true还是false；如item.Contains("_")==true

#### `BuildMemberInFilter`

```csharp
protected virtual ElasticQueryModel BuildMemberInFilter(MethodCallExpression methodExpress, bool isTrue)
```

构建成员的In过滤条件
new String[]{}.Contains(item.Name);

- `methodExpress`
- `isTrue`

---
