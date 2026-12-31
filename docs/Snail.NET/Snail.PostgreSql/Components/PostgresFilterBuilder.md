---
layout: default
title: PostgresFilterBuilder
parent: Components
ancestor: Snail.PostgreSql
nav_order: 1
---

> 源码 `src/Snail.PostgreSql/Components/PostgresFilterBuilder.cs` · 1 个公开类型 / 2 个公开成员 · [返回包目录](../README.html)

---

## 类 `PostgresFilterBuilder`

> 命名空间 `Snail.PostgreSql.Components` · 定义于第 12 行

```csharp
public sealed class PostgresFilterBuilder<DbModel> : SqlFilterBuilder<DbModel> where DbModel : class
```

Postgres数据库过滤条件构建器

- 类型参数 `DbModel`：数据库实体；需被`DbTableAttribute`特性标记

### 构造方法

| 名称 | 签名 | 说明 |
| --- | --- | --- |
| `PostgresFilterBuilder` | `public PostgresFilterBuilder(DbFilterFormatter? formatter, Func<string, string> dbFieldNameFunc, string parameterToken) : base(formatter, dbFieldNameFunc, parameterToken)` | 构造方法 |

**`PostgresFilterBuilder` 补充说明**

- `formatter`：过滤表达式格式化器；为null使用默认的
- `dbFieldNameFunc`：数据库字段名称处理委托；key为属性名，返回字段名
- `parameterToken`：参数前缀

### 方法

#### `BuildMemberInFilter`

```csharp
protected override string BuildMemberInFilter(MethodCallExpression methodExpress, bool isTrue, IDictionary<string, object> param)
```

构建成员的In过滤条件
new String[]{}.Contains(item.Name);

- `methodExpress`
- `isTrue`
- `param`

---
