---
layout: default
title: XmlExtensions
parent: "Xml / Extensions"
ancestor: Snail.Utilities
nav_order: 1
---

> 源码 `src/Snail.Utilities/Xml/Extensions/XmlExtensions.cs` · 1 个公开类型 / 8 个公开成员 · [返回包目录](../../README.html)

---

## 类 `XmlExtensions`

> 命名空间 `Snail.Utilities.Xml.Extensions` · 定义于第 7 行

```csharp
public static class XmlExtensions
```

Xml相关扩展方法

### 方法

#### `GetAttribute`

```csharp
public static string GetAttribute(this XmlNode node, in string attrName)
```

获取节点属性值；属性值为null返回String.Empty

- `node`
- `attrName`：要获取的属性名称

#### `ToDictionary`

```csharp
public static Dictionary<string, string> ToDictionary(this XmlAttributeCollection attrs)
```

属性集合转成字典对象；属性值会自动去前后空格

- `attrs`

**返回**：属性字典；强制非null

#### `Any`

```csharp
public static bool Any(this XmlNodeList nodes)
```

是否存在符合条件的数据

- `nodes`

#### `Any`

```csharp
public static bool Any(this XmlNodeList nodes, Predicate<XmlNode> predicate)
```

是否存在符合条件的数据

- `nodes`
- `predicate`：断言条件

#### `Select`

```csharp
public static IEnumerable<T> Select<T>(this XmlNodeList nodes, Func<XmlNode, T> func)
```

将XmlNodeList转成新的可枚举对象

- 类型参数 `T`：集合数据对象
- `nodes`：节点集合
- `func`：新的对象构建委托

#### `ForEach`

```csharp
public static void ForEach(this XmlNodeList nodes, in Action<XmlNode> action)
```

遍历xml节点

- `nodes`：要遍历的xml节点集合
- `action`：xml节点遍历回调；为null的节点，不会调用此回调

#### `ToDictionary`

```csharp
public static IDictionary<TKey, TValue> ToDictionary<TKey, TValue>(this XmlNodeList nodes, Func<XmlNode, TKey> keyFunc, Func<XmlNode, TValue> valueFunc) where TKey : notnull
```

将XmlNodeList转成字典对象

**说明 / 注意事项**

具有局限性，不开放给外部使用

- 类型参数 `TKey`：字典Key类型
- 类型参数 `TValue`：字典Value类型
- `nodes`：节点集合
- `keyFunc`：key值获取委托
- `valueFunc`：value值获取委托

**返回**：字典对象

#### `ToDictionary`

```csharp
public static IDictionary<string, string> ToDictionary(this XmlNodeList nodes, string title)
```

将XmlNodeList转成String的字典对象

1、xmlnode节点的key属性作为字典key；value属性作为字典value值

2、确保xml节点的key、value属性存在，且值不为空，为空会报错

**说明 / 注意事项**

具有局限性，不开放给外部使用

- `nodes`：xml节点
- `title`：操作失败时的提示语

---
