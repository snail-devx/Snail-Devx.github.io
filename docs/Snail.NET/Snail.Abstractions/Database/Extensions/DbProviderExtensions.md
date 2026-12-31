---
layout: default
title: DbProviderExtensions
parent: "Database / Extensions"
ancestor: Snail.Abstractions
nav_order: 3
---

> 源码 `src/Snail.Abstractions/Database/Extensions/DbProviderExtensions.cs` · 1 个公开类型 / 7 个公开成员 · [返回包目录](../../README.html)

---

## 类 `DbProviderExtensions`

> 命名空间 `Snail.Abstractions.Database.Extensions` · 定义于第 10 行

```csharp
public static class DbProviderExtensions
```

`IDbProvider`扩展方法

### 方法

#### `Load`

```csharp
public async Task<DbModel?> Load<DbModel, IdType>(IdType id) where DbModel : class where IdType : notnull
```

基于主键id值加载数据

- 类型参数 `DbModel`：数据库实体；需被`DbTableAttribute`特性标记
- 类型参数 `IdType`：主键的数据类型，确保和数据实体标记的主键字段类型一致
- `id`：主键Id

#### `Load`

```csharp
public Task<IList<DbModel>> Load<DbModel>(IList<string> ids) where DbModel : class
```

基于主键id值加载数据

- 类型参数 `DbModel`：数据库实体；需被`DbTableAttribute`特性标记
- `ids`：主键Id集合

#### `Load`

```csharp
public async Task<DbModel?> Load<DbModel>(string id) where DbModel : class
```

基于主键id值加载数据

- 类型参数 `DbModel`：数据库实体；需被`DbTableAttribute`特性标记
- `id`：主键Id

#### `Update`

```csharp
public Task<long> Update<DbModel, IdType>(IdType id, IDictionary<string, object?> updates) where DbModel : class where IdType : notnull
```

基于主键id值更新数据

**说明 / 注意事项**

不支持指定数据分片路由；若需要，请使用`AsUpdatable`方法

- 类型参数 `DbModel`：数据库实体；需被`DbTableAttribute`特性标记
- 类型参数 `IdType`：主键的数据类型，确保和数据实体标记的主键字段类型一致
- `id`：要更新的数据主键id值
- `updates`：要更新的数据；key为DbModel的属性名称，Value为具体值

**返回**：更新的数据条数

#### `Update`

```csharp
public Task<long> Update<DbModel>(IList<string> ids, IDictionary<string, object?> updates) where DbModel : class
```

基于主键id值更新数据

**说明 / 注意事项**

不支持指定数据分片路由；若需要，请使用`AsUpdatable`方法

- 类型参数 `DbModel`：数据库实体；需被`DbTableAttribute`特性标记
- `ids`：要更新的数据主键id值集合
- `updates`：要更新的数据；key为DbModel的属性名称，Value为具体值

**返回**：更新的数据条数

#### `Update`

```csharp
public Task<long> Update<DbModel>(string id, IDictionary<string, object?> updates) where DbModel : class
```

基于主键id值更新数据

**说明 / 注意事项**

不支持指定数据分片路由；若需要，请使用`AsUpdatable`方法

- 类型参数 `DbModel`：数据库实体；需被`DbTableAttribute`特性标记
- `id`：要更新的数据主键id值
- `updates`：要更新的数据；key为DbModel的属性名称，Value为具体值

**返回**：更新的数据条数

#### `Delete`

```csharp
public Task<long> Delete<DbModel>(params IList<string> ids) where DbModel : class
```

删除数据

1、主键id为字符串

- 类型参数 `DbModel`：数据库实体；需被`DbTableAttribute`特性标记
- `ids`

---
