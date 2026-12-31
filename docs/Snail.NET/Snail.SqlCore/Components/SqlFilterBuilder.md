---
layout: default
title: SqlFilterBuilder
parent: Components
ancestor: Snail.SqlCore
nav_order: 3
---

> 源码 `src/Snail.SqlCore/Components/SqlFilterBuilder.cs` · 1 个公开类型 / 13 个公开成员 · [返回包目录](../README.html)

---

## 类 `SqlFilterBuilder`

> 命名空间 `Snail.SqlCore.Components` · 定义于第 14 行

```csharp
public class SqlFilterBuilder<DbModel> where DbModel : class
```

关系型数据库过滤条件构建器

- 类型参数 `DbModel`：数据库实体；需被`DbTableAttribute`特性标记

### 构造方法

| 名称 | 签名 | 说明 |
| --- | --- | --- |
| `SqlFilterBuilder` | `public SqlFilterBuilder(DbFilterFormatter? formatter, Func<string, string> dbFieldNameFunc, string parameterToken)` | 构造方法 |

**`SqlFilterBuilder` 补充说明**

- `formatter`：过滤表达式格式化器；为null使用默认的
- `dbFieldNameFunc`：数据库字段名称处理委托；key为属性名，返回字段名
- `parameterToken`：参数前缀

### 字段

| 名称 | 签名 | 说明 |
| --- | --- | --- |
| `Formatter` | `protected readonly DbFilterFormatter Formatter` | 过滤条件格式化器 |
| `ParameterToken` | `protected readonly string ParameterToken` | 参数前缀 |

### 方法

#### `BuildFilter`

```csharp
public string BuildFilter(IList<Expression<Func<DbModel, bool>>> filters, out IDictionary<string, object> param)
```

构建过滤条件；不允许子类new覆盖

- `filters`：过滤条件表达式集合
- `param`：过滤条件中的参数化对象，key为参数名称、value为参数值

**返回**：不带Where的条件过滤sql语句

#### `StartBuildFilter`

```csharp
protected virtual string StartBuildFilter(Expression express, IDictionary<string, object> param)
```

开始构建过滤条件

- `express`
- `param`：过滤条件中的参数化对象，确保一直往下传递，避免中途断掉；key为参数名称，value为参数值

#### `BuildCompareFilter`

```csharp
protected virtual string BuildCompareFilter(BinaryExpression binary, IDictionary<string, object> param)
```

构建比较类型过滤条件：== != > >= < <=，或者"".contains，[].Contains

- `binary`
- `param`：过滤条件中的参数化对象，确保一直往下传递，避免中途断掉；key为参数名称，value为参数值

#### `BuildAndOrFilter`

```csharp
protected virtual string BuildAndOrFilter(string linkChar, BinaryExpression binary, IDictionary<string, object> param)
```

构建And、Or过滤条件：&& ||

- `linkChar`：链接符，and、or
- `binary`
- `param`

#### `BuildMemberCompareFilter`

```csharp
protected virtual string BuildMemberCompareFilter(MemberExpression leftMember, ExpressionType compareType, ConstantExpression rightConst, IDictionary<string, object> param)
```

构建成员节点的比较过滤条件
item.Name==null

- `leftMember`：左侧成员节点
- `compareType`：比较类型 = != > >= < <=
- `rightConst`：右侧常量节点 null 1、“1”
- `param`

#### `BuildMemberLikeFilter`

```csharp
protected virtual string BuildMemberLikeFilter(MemberExpression member, MethodCallExpression methodExpress, bool isTrue, IDictionary<string, object> param)
```

构建成员的like查询过滤条件
item.Name.StartsWith("")
item.Name.EndsWith("")
item.Name.Contains("")

- `member`：哪个成员调用的，如Item.Name
- `methodExpress`：调用文本搜索的表达式，如item.Name.Contains
- `isTrue`：方法调用是true还是false；如item.Contains("_")==true
- `param`

#### `BuildMemberInFilter`

```csharp
protected virtual string BuildMemberInFilter(MethodCallExpression methodExpress, bool isTrue, IDictionary<string, object> param)
```

构建成员的In过滤条件
new String[]{}.Contains(item.Name);

- `methodExpress`
- `isTrue`
- `param`

#### `BuildTextLikeParamValue`

```csharp
protected virtual string BuildTextLikeParamValue(string value)
```

构建like参数值
1、主要解决like查询时，查询值包含特定关键字的情况

- `value`

#### `GetDbFieldName`

```csharp
protected string GetDbFieldName(string propertyName)
```

构建成员的数据字段名：为空报错

- `propertyName`
- 异常 `KeyNotFoundException`

#### `BuildSqlParameter`

```csharp
protected string BuildSqlParameter(object paramValue, IDictionary<string, object> param)
```

构建sql的参数

- `paramValue`：参数值
- `param`：参数字典

**返回**：参数化后的参数名称

---
