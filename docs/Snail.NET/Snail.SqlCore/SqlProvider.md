---
layout: default
title: SqlProvider
parent: Snail.SqlCore
ancestor: Snail.SqlCore
nav_order: 4
---

> 源码 `src/Snail.SqlCore/SqlProvider.cs` · 1 个公开类型 / 28 个公开成员 · [返回包目录](README.html)

---

## 类 `SqlProvider`

> 命名空间 `Snail.SqlCore` · 定义于第 18 行

```csharp
public abstract class SqlProvider : DbProvider, IDbProvider, ISqlProvider
```

`IDbProvider`的【关系型数据库】抽象实现

### 构造方法

| 名称 | 签名 | 说明 |
| --- | --- | --- |
| `SqlProvider` | `public SqlProvider(IDbServerOptions server) : base(server)` | 构造方法 |

**`SqlProvider` 补充说明**

- `server`：数据库服务器配置选项

### 属性

| 名称 | 签名 | 说明 |
| --- | --- | --- |
| `DbType` | `public abstract Abstractions.Database.Enumerations.DbType DbType { get; }` | 数据库类型 |
| `DbFactory` | `public abstract DbProviderFactory DbFactory { get; }` | 数据库工厂，用于构建不同类型数据库连接 |
| `KeywordLeftToken` | `public abstract string KeywordLeftToken { get; }` | 关键字左侧标记：用于解决sql关键字做表名、字段名时的问题 |
| `KeywordRightToken` | `public abstract string KeywordRightToken { get; }` | 关键字右侧标记：用于解决sql关键字做表名、字段名时的问题 |
| `ParameterToken` | `public abstract string ParameterToken { get; }` | 参数标记；防止sql注入时，参数化使用 |

### 方法

#### `Insert`

```csharp
async Task<bool> IDbProvider.Insert<DbModel>(params IList<DbModel> models) where DbModel : class
```

插入数据

- 类型参数 `DbModel`：数据库实体；需被`DbTableAttribute`特性标记
- `models`：数据对象集合；可变参数，至少传入一个

#### `Save`

```csharp
async Task<bool> IDbProvider.Save<DbModel>(params IList<DbModel> models) where DbModel : class
```

保存数据：存在覆盖，不存在插入

注意事项：数据库实现时是先删除后插入

- 类型参数 `DbModel`：数据库实体；需被`DbTableAttribute`特性标记
- `models`：要保存的数据实体对象集合

**返回**：保存成功返回true；否则返回false

#### `Load`

```csharp
async Task<IList<DbModel>> IDbProvider.Load<DbModel, IdType>(IList<IdType> ids)
```

基于主键id值加载数据，此接口仅支持单主键

**说明 / 注意事项**

1、不支持指定数据分片路由；若需要，请使用`AsQueryable`方法

- 类型参数 `DbModel`：数据库实体；需被`DbTableAttribute`特性标记
- 类型参数 `IdType`：主键的数据类型，确保和数据实体标记的主键字段类型一致
- `ids`：要加载的数据主键id值集合

**返回**：数据实体集合

#### `Update`

```csharp
async Task<long> IDbProvider.Update<DbModel, IdType>(IList<IdType> ids, IDictionary<string, object?> updates)
```

基于主键id值更新数据，此接口仅支持单主键

**说明 / 注意事项**

不支持指定数据分片路由；若需要，请使用`AsUpdatable`方法

- 类型参数 `DbModel`：数据库实体；需被`DbTableAttribute`特性标记
- 类型参数 `IdType`：主键的数据类型，确保和数据实体标记的主键字段类型一致
- `ids`：要更新的数据主键id值集合
- `updates`：要更新的数据；key为DbModel的属性名称，Value为具体值

**返回**：更新的数据条数

#### `Delete`

```csharp
async Task<long> IDbProvider.Delete<DbModel, IdType>(params IList<IdType> ids)
```

基于主键id值删除数据，此接口仅支持单主键

**说明 / 注意事项**

不支持指定数据分片路由；若需要，请使用`AsDeletable`方法

- 类型参数 `DbModel`：数据库实体；需被`DbTableAttribute`特性标记
- 类型参数 `IdType`：主键的数据类型，确保和数据实体标记的主键字段类型一致
- `ids`：要删除的数据主键id值集合

**返回**：删除的数据条数

#### `AsQueryable`

```csharp
IDbQueryable<DbModel> IDbProvider.AsQueryable<DbModel>(string? routing) where DbModel : class
```

构建数据库查询接口；用于完成符合条件数据的查询、排序、分页等操作

- 类型参数 `DbModel`：数据库实体；需被`DbTableAttribute`特性标记
- `routing`：路由Key；实现查询分片数据逻辑，具体看数据库是否支持；数据表是否配置分片

**返回**：接口实例

#### `AsUpdatable`

```csharp
IDbUpdatable<DbModel> IDbProvider.AsUpdatable<DbModel>(string? routing) where DbModel : class
```

构建数据库更新接口；用于完成符合条件数据的更新操作

- 类型参数 `DbModel`：数据库实体；需被`DbTableAttribute`特性标记
- `routing`：路由Key；实现更新分片数据逻辑，具体看数据库是否支持；数据表是否配置分片

**返回**：接口实例

#### `AsDeletable`

```csharp
IDbDeletable<DbModel> IDbProvider.AsDeletable<DbModel>(string? routing) where DbModel : class
```

构建数据库删除接口；用于完成符合条件数据的删除操作

- 类型参数 `DbModel`：数据库实体；需被`DbTableAttribute`特性标记
- `routing`：路由Key；实现删除分片数据逻辑，具体看数据库是否支持；数据表是否配置分片

**返回**：接口实例

#### `GetTableName`

```csharp
public virtual string GetTableName<DbModel>() where DbModel : class
```

获取数据库表名称

- 类型参数 `DbModel`：数据库实体；需被`DbTableAttribute`特性标记

#### `GetDbFieldName`

```csharp
public virtual string GetDbFieldName<DbModel>(string propertyName, string title) where DbModel : class
```

基于属性获取对应的数据库字段名称

- 类型参数 `DbModel`：数据库实体；需被`DbTableAttribute`特性标记
- `propertyName`：属性名称
- `title`：用途标题，报错使用

#### `BuildQuerySql`

```csharp
public virtual string BuildQuerySql<DbModel>(SelectUsageType usageType, string filterSql, IList<string>? selectFields = null, IList<KeyValuePair<string, bool>>? sorts = null, int? skip = null, int? take = null) where DbModel : class
```

构建Select查询操作语句

- 类型参数 `DbModel`：数据库实体；需被`DbTableAttribute`特性标记
- `usageType`：select的用户，字段数据选择、any数据判断，数据量、、、
- `filterSql`：数据过滤条件sql；必填；不带Where条件；注意sql注入
- `selectFields`：需要返回的数据字段集合，值为DbModel属性名；为null、空则返回所有字段
- `sorts`：排序配置，key为DbModel的属性名，Value为true升序/false降序
- `skip`：分页跳过多少页
- `take`：分页取多少页数据

**返回**：完整可执行的sql查询语句

#### `BuildInFilter`

```csharp
public virtual string BuildInFilter<DbModel>(DbModelField field, object values, out IDictionary<string, object> param) where DbModel : class
```

构建In查询条件

- 类型参数 `DbModel`：数据库实体；需被`DbTableAttribute`特性标记
- `field`：要进行in查询的字段
- `values`：in查询值，这里涉及到类型不确定，强制为object，但实际值为`field`中类型值
- `param`：where条件参数化对象；key为参数名称，value为具体参数值

**返回**：不带Where关键字的条件过滤语句，示例：id= @id 或者 id in $ids;

#### `BuildSelectSql`

```csharp
protected virtual string BuildSelectSql<DbModel>(IList<string>? selects) where DbModel : class
```

构建select查询的字段sql

1、对字段进行as重命名，确保和DbModel的属性名称对应上

- 类型参数 `DbModel`：数据库实体；需被`DbTableAttribute`特性标记
- `selects`：为null则直接返回所有字段

**返回**：带有Select查询的语句；select 字段信息 from 表名称

#### `BuildSortSql`

```csharp
protected virtual string? BuildSortSql<DbModel>(IList<KeyValuePair<string, bool>>? sorts) where DbModel : class
```

构建排序的sql语句

- 类型参数 `DbModel`：数据库实体；需被`DbTableAttribute`特性标记
- `sorts`

**返回**：返回值不带 order by的排序信息。示例：Id ASC,Name DESC

#### `BuildWhereSortLimitSql`

```csharp
protected virtual string BuildWhereSortLimitSql<DbModel>(string filterSql, IList<KeyValuePair<string, bool>>? sorts, int? skip, int? take) where DbModel : class
```

构建Where+Sort+Limit相关sql语句

- 类型参数 `DbModel`：数据库实体；需被`DbTableAttribute`特性标记
- `filterSql`：数据过滤条件sql；必填；不带Where条件；注意sql注入
- `sorts`：排序配置，key为DbModel的属性名，Value为true升序/false降序
- `skip`：分页跳过多少页
- `take`：分页取多少页数据

**返回**：带有WHERE 的sql语句

#### `BuildInsertSql`

```csharp
public virtual string BuildInsertSql<DbModel>() where DbModel : class
```

构建插入数据的sql语句

- 类型参数 `DbModel`：数据库实体；需被`DbTableAttribute`特性标记

#### `BuildUpdateSql`

```csharp
public virtual string BuildUpdateSql<DbModel>(IDictionary<string, object?> updates, string filterSql, IDictionary<string, object> filterParam, out IDictionary<string, object> param) where DbModel : class
```

构建Update更新操作sql

- 类型参数 `DbModel`：数据库实体；需被`DbTableAttribute`特性标记
- `updates`：要更新的数据；key为DbModel的属性名称，Value为具体值
- `filterSql`：数据过滤条件sql；必填；不带Where条件；注意sql注入
- `filterParam`：数据过滤条件参数字典；key为DbModel的参数名称，value为参数值
- `param`：更新语句的参数化字典，自动合并过滤条件参数；key为参数名称，value为参数值。防止sql注入

**返回**：完整可执行的sql语句

#### `BuildDeleteSql`

```csharp
public virtual string BuildDeleteSql<DbModel>(string filterSql) where DbModel : class
```

构建Delete删除操作sql

- 类型参数 `DbModel`：数据库实体；需被`DbTableAttribute`特性标记
- `filterSql`：数据过滤条件sql；必填；不带Where条件；注意sql注入

**返回**：完整可执行的sql语句

#### `CombineSql`

```csharp
public virtual string CombineSql(params string[] sqls) => sqls.AsString(";\r\n")
```

合并多个sql语句

- `sqls`：sql语句集合

#### `CreateConnection`

```csharp
public virtual DbConnection CreateConnection(bool isReadAction = true)
```

创建数据库连接

- `isReadAction`：是读操作，还是写操作；默认读操作

#### `RunDbAction`

```csharp
public T RunDbAction<T>(Func<DbConnection, T> dbAction, bool isReadAction = true, bool needTransaction = false)
```

执行数据库操作

- 类型参数 `T`：执行数据库操作返回值类型
- `dbAction`：要执行的数据库操作
- `isReadAction`：操作数据库时，是读操作还是写操作；默认读操作
- `needTransaction`：是否需要事务，默认不需要

**返回**：数据库操作返回值

#### `GetFilterBuilder`

```csharp
public virtual SqlFilterBuilder<DbModel> GetFilterBuilder<DbModel>() where DbModel : class
```

获取sql过滤条件构建器

---
