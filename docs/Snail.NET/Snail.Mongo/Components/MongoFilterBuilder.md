---
layout: default
title: MongoFilterBuilder
parent: Components
ancestor: Snail.Mongo
nav_order: 2
---

> 源码 `src/Snail.Mongo/Components/MongoFilterBuilder.cs` · 1 个公开类型 / 11 个公开成员 · [返回包目录](../README.html)

---

## 类 `MongoFilterBuilder`

> 命名空间 `Snail.Mongo.Components` · 定义于第 16 行

```csharp
public class MongoFilterBuilder<DbModel> where DbModel : class
```

Mongo过滤条件构建器

- 类型参数 `DbModel`：数据库实体；需被`DbTableAttribute`特性标记

### 构造方法

| 名称 | 签名 | 说明 |
| --- | --- | --- |
| `MongoFilterBuilder` | `public MongoFilterBuilder(DbFilterFormatter? formatter = null)` | 构造方法 |

**`MongoFilterBuilder` 补充说明**

- `formatter`：过滤条件格式化器：为null使用默认的

### 字段

| 名称 | 签名 | 说明 |
| --- | --- | --- |
| `Default` | `public static readonly MongoFilterBuilder<DbModel> Default = new MongoFilterBuilder<DbModel>()` | 默认的过滤条件过滤器 |
| `Formatter` | `protected readonly DbFilterFormatter Formatter` | 过滤条件格式化器 |

### 方法

#### `BuildFilter`

```csharp
public FilterDefinition<DbModel> BuildFilter(List<Expression<Func<DbModel, bool>>> filters)
```

构建过滤条件；不允许子类new覆盖

- `filters`

#### `StartBuildFilter`

```csharp
protected virtual FilterDefinition<DbModel> StartBuildFilter(Expression express)
```

开始构建过滤条件

- `express`

#### `BuildCompareFilter`

```csharp
protected virtual FilterDefinition<DbModel> BuildCompareFilter(BinaryExpression binary)
```

构建比较类型过滤条件：== != > >= < <=，或者"".contains，[].Contains

- `binary`

#### `BuildAndOrFilter`

```csharp
protected virtual FilterDefinition<DbModel> BuildAndOrFilter(BinaryExpression binary, Func<FilterDefinition<DbModel>[], FilterDefinition<DbModel>> linkFunc)
```

构建And、Or过滤条件：&& ||

- `binary`
- `linkFunc`

#### `BuildMemberCompareFilter`

```csharp
protected virtual FilterDefinition<DbModel> BuildMemberCompareFilter(MemberExpression leftMember, ExpressionType compareType, ConstantExpression rightConst)
```

构建成员节点的比较过滤条件
item.Name==null

- `leftMember`：左侧成员节点
- `compareType`：比较类型 = != > >= < <=
- `rightConst`：右侧常量节点 null 1、“1”

#### `BuildMemberLikeFilter`

```csharp
protected virtual FilterDefinition<DbModel> BuildMemberLikeFilter(MemberExpression member, MethodCallExpression methodExpress, Boolean isTrue)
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
protected virtual FilterDefinition<DbModel> BuildMemberInFilter(MethodCallExpression methodExpress, bool isTrue)
```

构建成员的In过滤条件
new String[]{}.Contains(item.Name);

- `methodExpress`
- `isTrue`

#### `GetDbFieldName`

```csharp
protected string GetDbFieldName(string propertyName)
```

构建数据库字段名

- `propertyName`：属性名

---
