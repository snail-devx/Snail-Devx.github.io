---
layout: default
title: MongoHelper
parent: Utils
ancestor: Snail.Mongo
nav_order: 1
---

> 源码 `src/Snail.Mongo/Utils/MongoHelper.cs` · 1 个公开类型 / 24 个公开成员 · [返回包目录](../README.html)

---

## 类 `MongoHelper`

> 命名空间 `Snail.Mongo.Utils` · 定义于第 12 行

```csharp
public static class MongoHelper
```

MongoDB数据库访问时相关助手类

### 字段

| 名称 | 签名 | 说明 |
| --- | --- | --- |
| `PK_FIELDNAME` | `public const string PK_FIELDNAME = "_id"` | 主键Id字段名 |

### 方法

#### `BuildDocument`

```csharp
public static BsonDocument BuildDocument<DbModel>(DbModel model) where DbModel : class
```

【Bson序列化】构建DbModel的BsonDocument对象
内部会自动验证主键Id非空

- 类型参数 `DbModel`：数据库实体；需被`DbTableAttribute`特性标记
- `model`

#### `BuildDbModel`

```csharp
public static DbModel? BuildDbModel<DbModel>(BsonDocument? document) where DbModel : class
```

【Bson反序列化】构建BsonDocument的数据实体对象

- 类型参数 `DbModel`：数据库实体；需被`DbTableAttribute`特性标记
- `document`

#### `GetDatabase`

```csharp
public static IMongoDatabase GetDatabase(DbServerDescriptor dbServer)
```

获取MongoDB数据对象

- `dbServer`：数据库服务器配置

#### `CreateCollection`

```csharp
public static IMongoCollection<T> CreateCollection<T>(DbServerDescriptor dbServer, String tableName)
```

构建数据库连接

- 类型参数 `T`：连接对象类型
- `dbServer`：数据库服务器配置
- `tableName`：数据库名

#### `CreateCollection`

```csharp
public static IMongoCollection<DbModel> CreateCollection<DbModel>(DbServerDescriptor dbServer) where DbModel : class
```

基于数据库的数据实体对象构建数据库连接
1、分析出DbModel对应的特性标签，从而分析出数据表名称

- 类型参数 `DbModel`：数据库实体；需被`DbTableAttribute`特性标记
- `dbServer`：数据库服务器配置

#### `CreateBsonCollection`

```csharp
public static IMongoCollection<BsonDocument> CreateBsonCollection<DbModel>(DbServerDescriptor dbServer) where DbModel : class
```

基于数据库的数据实体对象构建基于BsonDocument对象的数据库连接
1、分析出DbModel对应的特性标签，从而分析出数据表名称

- 类型参数 `DbModel`：数据库实体；需被`DbTableAttribute`特性标记
- `dbServer`：数据库服务器配置

#### `TryRegisterClassMap`

```csharp
public static void TryRegisterClassMap<DbModel>() where DbModel : class
```

尝试注册类型的ClassMap

1、确保在使用之前先注册，并只注册一次；否则可能导致重复注册

2、提前进行bson相关注册；并进行字段名称、主键、new重写属性等处理

- 类型参数 `DbModel`

#### `TryRegisterClassMap`

```csharp
public static void TryRegisterClassMap(Type type)
```

尝试注册类型的ClassMap

1、确保在使用之前先注册，并只注册一次；否则可能导致重复注册

2、提前进行bson相关注册；并进行字段名称、主键、new重写属性等处理

- `type`

#### `InferBsonMemberMap`

```csharp
public static BsonMemberMap? InferBsonMemberMap(Type type, string memberName)
```

基于C#成员名称，推断类型中的最符合条件的成员信息

- `type`
- `memberName`

#### `All`

```csharp
public static FilterDefinition<DbModel> All<DbModel>() where DbModel : class
```

恒true

**说明 / 注意事项**

_id始终存在，构建 _id !=null 为恒true条件

- 类型参数 `DbModel`

#### `None`

```csharp
public static FilterDefinition<DbModel> None<DbModel>() where DbModel : class
```

恒false

- 类型参数 `DbModel`

#### `Eq`

```csharp
public static FilterDefinition<DbModel> Eq<DbModel>(string field, object? value) where DbModel : class
```

等于

- 类型参数 `DbModel`
- `field`：数据库字段名
- `value`：字段值

#### `Ne`

```csharp
public static FilterDefinition<DbModel> Ne<DbModel>(string field, object? value) where DbModel : class
```

不等于

- 类型参数 `DbModel`
- `field`：数据库字段名
- `value`：字段值

#### `Gt`

```csharp
public static FilterDefinition<DbModel> Gt<DbModel>(string field, object value) where DbModel : class
```

大于

- 类型参数 `DbModel`
- `field`：数据库字段名
- `value`：字段值

#### `Gte`

```csharp
public static FilterDefinition<DbModel> Gte<DbModel>(string field, object value) where DbModel : class
```

大于等于

- 类型参数 `DbModel`
- `field`：数据库字段名
- `value`：字段值

#### `Lt`

```csharp
public static FilterDefinition<DbModel> Lt<DbModel>(string field, object value) where DbModel : class
```

小于

- 类型参数 `DbModel`
- `field`：数据库字段名
- `value`：字段值

#### `Lte`

```csharp
public static FilterDefinition<DbModel> Lte<DbModel>(string field, object value) where DbModel : class
```

小于等于

- 类型参数 `DbModel`
- `field`：数据库字段名
- `value`：字段值

#### `In`

```csharp
public static FilterDefinition<DbModel> In<DbModel>(string field, object value) where DbModel : class
```

In

- 类型参数 `DbModel`
- `field`：数据库字段名
- `value`：字段值

#### `Nin`

```csharp
public static FilterDefinition<DbModel> Nin<DbModel>(string field, object value) where DbModel : class
```

Not In

- 类型参数 `DbModel`
- `field`：数据库字段名
- `value`：字段值

#### `Like`

```csharp
public static FilterDefinition<DbModel> Like<DbModel>(string field, Regex regex) where DbModel : class
```

Like

- 类型参数 `DbModel`
- `field`：数据库字段名
- `regex`：正则匹配

#### `Nlike`

```csharp
public static FilterDefinition<DbModel> Nlike<DbModel>(string field, Regex regex) where DbModel : class
```

Not Like

- 类型参数 `DbModel`
- `field`：数据库字段名
- `regex`：正则匹配

#### `BuildFieldFilter`

```csharp
public static BsonDocument BuildFieldFilter<FieldType>(DbModelField dbField, IList<FieldType> fieldValues)
```

构建指定字段的过滤条件；

- 类型参数 `FieldType`
- `dbField`：数据库字段
- `fieldValues`：字段值；多个则用in查询，单个用==查询

**返回**：{fieldName:{$in:[fieldValue,fieldValue2......]}}

#### `BuildUpdate`

```csharp
public static UpdateDefinition<DbModel> BuildUpdate<DbModel>(IDictionary<string, object?> data)
```

构建更新时的数据

- 类型参数 `DbModel`：数据库实体；需被`DbTableAttribute`特性标记
- `data`

---
