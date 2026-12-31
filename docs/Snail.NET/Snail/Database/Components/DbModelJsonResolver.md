---
layout: default
title: DbModelJsonResolver
parent: "Database / Components"
ancestor: Snail
nav_order: 4
---

> 源码 `src/Snail/Database/Components/DbModelJsonResolver.cs` · 1 个公开类型 / 2 个公开成员 · [返回包目录](../../README.html)

---

## 类 `DbModelJsonResolver`

> 命名空间 `Snail.Database.Components` · 定义于第 13 行

```csharp
public sealed class DbModelJsonResolver : DefaultContractResolver
```

数据库实体JSON数据解析器

1、进行JSON序列化和反序列化时，把DbModel的属性名映射为`Name`值

2、剔除掉`Ignored`为true的属性映射

### 构造方法

| 名称 | 签名 | 说明 |
| --- | --- | --- |
| `DbModelJsonResolver` | `public DbModelJsonResolver(DbModelTable table)` | 构造方法 |

**`DbModelJsonResolver` 补充说明**

- `table`

### 方法

#### `CreateProperties`

```csharp
protected override IList<JsonProperty> CreateProperties(Type type, MemberSerialization memberSerialization)
```

创建指定类型的字段属性映射

- `type`
- `memberSerialization`

---
