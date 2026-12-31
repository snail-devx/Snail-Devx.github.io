---
layout: default
title: RunContext
parent: Common
ancestor: Snail.Utilities
nav_order: 10
---

> 源码 `src/Snail.Utilities/Common/RunContext.cs` · 1 个公开类型 / 12 个公开成员 · [返回包目录](../README.html)

---

## 类 `RunContext`

> 命名空间 `Snail.Utilities.Common` · 定义于第 14 行

```csharp
public sealed class RunContext
```

运行时上下文；用于跨方法、类共享数据

1、使用RunContext.Current逻辑；实现主子线程上下文共享机制；多线程操作时线程安全

2、整体框架运行中，需要动态获取运行时上下文时，会强制始终此对象

3、提供可脱离线程共享机制下的上下文对象，RunContext.New、、

### 构造方法

| 名称 | 签名 | 说明 |
| --- | --- | --- |
| `RunContext` | `public RunContext(RunContext? parent = null)` | 构造方法 |

**`RunContext` 补充说明**

- `parent`：父级上下文对象，非null时从父级copy已有信息

### 属性

| 名称 | 签名 | 说明 |
| --- | --- | --- |
| `Current` | `public static RunContext Current => _context.GetOrSetValue(() => new RunContext())` | 当前上下文对象；不存在则使用构建一个RunContext实例 |
| `Empty` | `public static RunContext Empty => new()` | 空的运行时上下文 每次调用全新构建实例 |
| `ContextId` | `public string ContextId { private init; get; }` | 上下文Id，每个上下文实例唯一 等效于分布式系统中的 span_id |

### 方法

#### `Config`

```csharp
public static void Config(Func<string> idGenerator)
```

配置 运行时上下文

1、确保在程序启动时做好配置

2、确保不重复调用

- `idGenerator`：主键生成器；不能为null

#### `New`

```csharp
public static RunContext New()
```

构建新的运行时上下文

1、构建一个空的运行时上下文设置给`Current`

#### `Add`

```csharp
public RunContext Add<T>(string? key, T obj)
```

添加数据；若已经存在相同key类型数据，先替换

- 类型参数 `T`
- `key`：数据的key值；同一个类型，基于key做唯一区分。
- `obj`：数据实例

**返回**：自身，方便链式调用

#### `Get`

```csharp
public T? Get<T>(string? key = null)
```

获取数据

- 类型参数 `T`
- `key`：数据的key值；同一个类型，基于key做唯一区分。

**返回**：存在返回指定数据；否则返回类型默认值

#### `GetOrAdd`

```csharp
public T? GetOrAdd<T>(string? key, Func<string?, T> addFunc)
```

获取数据；若不存在则添加

- 类型参数 `T`
- `key`：数据的key值；同一个类型，基于key做唯一区分。
- `addFunc`

#### `Exists`

```csharp
public Boolean Exists<T>(string? key = null)
```

是否存在指定类型数据

- 类型参数 `T`
- `key`：数据的key值；同一个类型，基于key做唯一区分。

#### `Remove`

```csharp
public void Remove<T>(string? key = null)
```

移除数据

- 类型参数 `T`
- `key`：数据的key值；同一个类型，基于key做唯一区分。

#### `ForEach`

```csharp
public void ForEach(Action<string?, Type, Object?> each)
```

遍历数据

- `each`：key，type，实例数据

---
