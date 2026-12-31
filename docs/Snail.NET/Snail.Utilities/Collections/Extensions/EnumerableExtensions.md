---
layout: default
title: EnumerableExtensions
parent: "Collections / Extensions"
ancestor: Snail.Utilities
nav_order: 2
---

> 源码 `src/Snail.Utilities/Collections/Extensions/EnumerableExtensions.cs` · 1 个公开类型 / 7 个公开成员 · [返回包目录](../../README.html)

---

## 类 `EnumerableExtensions`

> 命名空间 `Snail.Utilities.Collections.Extensions` · 定义于第 7 行

```csharp
public static class EnumerableExtensions
```

`IEnumerable{T}`对象扩展方法

### 方法

#### `ForEach`

```csharp
public void ForEach(Action<T> each)
```

遍历数据
1、不能终止循环遍历

- `each`

#### `ForEach`

```csharp
public void ForEach(Action<int, T> each)
```

遍历数据，给出当前数据索引位置
1、不能终止循环遍历
2、遍历动作可得到当前元素索引位置

- `each`：遍历处理动作；参数：索引位置、当前元素

#### `AppendTo`

```csharp
public void AppendTo(ref List<T>? list)
```

将ts数据追加到指定的list集合中

- `list`：目标集合；追加数据时，若list为null，自动构建一个新的

#### `AppendTo`

```csharp
public IEnumerable<T> AppendTo(List<T> target)
```

将`ts`数据追加到`target`列表

- `target`：追加到的目标列表对象

**返回**：源数据对象

#### `AppendTo`

```csharp
public IEnumerable<T> AppendTo(IList<T> target)
```

将`ts`数据追加到`target`列表

- `target`：追加到的目标列表对象

**返回**：源数据对象

#### `AsString`

```csharp
public string AsString(char separator) => Join(separator, ts)
```

遍历数据拼接成字符串

- `separator`：拼接的字符

#### `AsString`

```csharp
public string AsString(string separator) => Join(separator, ts)
```

遍历数据拼接成字符串

- `separator`：拼接的字符

---
