---
layout: default
title: DbModelProxy
parent: "Database / Components"
ancestor: Snail
nav_order: 5
---

> 源码 `src/Snail/Database/Components/DbModelProxy.cs` · 1 个公开类型 / 16 个公开成员 · [返回包目录](../../README.html)

---

## 类 `DbModelProxy`

> 命名空间 `Snail.Database.Components` · 定义于第 13 行

```csharp
public sealed class DbModelProxy : IDbModelProxy
```

数据库实体 代理类

### 属性

| 名称 | 签名 | 说明 |
| --- | --- | --- |
| `Table` | `public required DbModelTable Table { init; get; }` | 数据库实体表信息 |
| `TableName` | `public string TableName => Table.Name` | 数据库实体表名 |
| `PKField` | `public DbModelField PKField => Table.PKField` | 主键字段信息 |
| `FieldMap` | `public required IReadOnlyDictionary<string, DbModelField> FieldMap { init; get; }` | 数据库实体字段映射 1、Key为C#中的属性名称，Value为实体字段相关信息 |
| `JsonSetting` | `public required JsonSerializerSettings JsonSetting { init; get; }` | 数据库实体对应的Json序列化设置 |
| `CacheOptions` | `public required DbCacheAttribute? CacheOptions { get; init; }` | 数据库缓存标签 |

### 方法

#### `IsDbModel`

```csharp
public static bool IsDbModel<DbModel>(bool throwError = false)
```

判断指定类型是否是DbModel

- 类型参数 `DbModel`：数据库实体；需被`DbTableAttribute`特性标记
- `throwError`：不是是，是否报错

#### `IsDbModel`

```csharp
public static bool IsDbModel(Type type, bool throwError = false)
```

判断指定类型是否是DbModel

- `type`
- `throwError`：不是是，是否报错

#### `GetProxy`

```csharp
public static DbModelProxy GetProxy<DbModel>() where DbModel : class
```

获取数据库实体代理

- 类型参数 `DbModel`：数据库实体；需被`DbTableAttribute`特性标记

#### `GetProxy`

```csharp
public static DbModelProxy GetProxy(Type type)
```

获取数据库实体代理

- `type`：数据库实体类型，需采用`DbTableAttribute`标注

#### `GetField`

```csharp
public DbModelField GetField(string propertyName, string? title = null)
```

获取数据库字段信息；获取失败报错

1、报错信息格式：“无法查找`title` ?? `propertyName`对应的数据库字段信息”

- `propertyName`
- `title`：标题信息，为空时默认`propertyName`
- 异常 `KeyNotFoundException`：基于`propertyName`无法查到字段信息时

#### `GetField`

```csharp
public DbModelField GetField(MemberExpression member)
```

获取数据库字段信息：获取失败报错

- `member`

#### `ExtractDbFieldValue`

```csharp
public static object? ExtractDbFieldValue<DbModel>(DbModelField field, DbModel model) where DbModel : class
```

提取数据库字段值

从`model`中取传入字段`Property`对应的属性值

- `field`：字段信息
- `model`：模型实例

#### `ExtractDbFieldValues`

```csharp
public static object ExtractDbFieldValues<DbModel>(DbModelField field, IList<DbModel> models) where DbModel : class
```

提取数据库字段值

1、从传入的数据实体集合中提取指定字段值

2、用于把传入数据转成对应集合数据，满足pgsql等不能直接给参数赋值object，得是具体类型值的需求

- 类型参数 `DbModel`
- `field`：要提取值的数据字段，基于`Type`转换数据类型
- `models`

**返回**：提取的数据字段值集合，不知道具体数据类型，这里用object代替，实际上为 `List{Type}`

#### `BuildDbFieldValue`

```csharp
public static object? BuildDbFieldValue(DbModelField field, object? value)
```

构建数据库字段值

1、将传入的`value`值转成符合字段`Type`类型的值

- `field`：字段信息
- `value`：要转换的值

#### `BuildDbFieldValues`

```csharp
public static object BuildDbFieldValues(DbModelField field, object[] values)
```

批量构建数据库字段值

1、遍历传入的`values`值转成符合字段`Type`类型的值

- `field`
- `values`

---
