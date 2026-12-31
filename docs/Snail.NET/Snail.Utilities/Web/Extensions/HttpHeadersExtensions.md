---
layout: default
title: HttpHeadersExtensions
parent: "Web / Extensions"
ancestor: Snail.Utilities
nav_order: 1
---

> 源码 `src/Snail.Utilities/Web/Extensions/HttpHeadersExtensions.cs` · 1 个公开类型 / 3 个公开成员 · [返回包目录](../../README.html)

---

## 类 `HttpHeadersExtensions`

> 命名空间 `Snail.Utilities.Web.Extensions` · 定义于第 7 行

```csharp
public static class HttpHeadersExtensions
```

`HttpHeaders`扩展方法

### 方法

#### `Set`

```csharp
public T Set(string name, string value)
```

设置Header；存在覆盖，不存在添加

1、先移除key为`name`的所有header数据，再添加

- `name`：名称；确保非空，否则报错
- `value`

#### `TrySet`

```csharp
public T TrySet(bool condition, string name, string value)
```

尝试设置Header；存在覆盖，不存在添加

- `condition`：条件为true时，设置Header数据
- `name`：名称；确保非空，否则报错
- `value`

#### `TryAdd`

```csharp
public T TryAdd(bool condition, string name, string value)
```

尝试添加Header

- `condition`：条件为true时，添加Header数据
- `name`：名称；确保非空，否则报错
- `value`

---
